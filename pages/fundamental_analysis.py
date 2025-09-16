import streamlit as st
import pandas as pd
import yfinance as yf
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
from datetime import datetime, timedelta


def load_nifty500_companies():
    """Load NIFTY 500 companies data"""
    companies = {
        'RELIANCE.NS': 'Reliance Industries Limited',
        'TCS.NS': 'Tata Consultancy Services Limited',
        'HDFCBANK.NS': 'HDFC Bank Limited',
        'INFY.NS': 'Infosys Limited',
        'HINDUNILVR.NS': 'Hindustan Unilever Limited',
        'ICICIBANK.NS': 'ICICI Bank Limited',
        'KOTAKBANK.NS': 'Kotak Mahindra Bank Limited',
        'SBIN.NS': 'State Bank of India',
        'BHARTIARTL.NS': 'Bharti Airtel Limited',
        'ITC.NS': 'ITC Limited',
        'ASIANPAINT.NS': 'Asian Paints Limited',
        'LT.NS': 'Larsen & Toubro Limited',
        'AXISBANK.NS': 'Axis Bank Limited',
        'MARUTI.NS': 'Maruti Suzuki India Limited',
        'SUNPHARMA.NS': 'Sun Pharmaceutical Industries Limited',
        'ULTRACEMCO.NS': 'UltraTech Cement Limited',
        'TITAN.NS': 'Titan Company Limited',
        'WIPRO.NS': 'Wipro Limited',
        'NESTLEIND.NS': 'Nestle India Limited',
        'POWERGRID.NS': 'Power Grid Corporation of India Limited'
    }
    return companies


@st.cache_data(ttl=3600)  # Cache for 1 hour
def fetch_company_info(symbol):
    """Fetch comprehensive company information"""
    try:
        ticker = yf.Ticker(symbol)
        info = ticker.info
        return info
    except Exception as e:
        st.error(f"Error fetching company info for {symbol}: {str(e)}")
        return {}


@st.cache_data(ttl=3600)
def fetch_financial_data(symbol):
    """Fetch financial statements data"""
    try:
        ticker = yf.Ticker(symbol)

        # Get financial statements
        financials = ticker.financials
        balance_sheet = ticker.balance_sheet
        cash_flow = ticker.cashflow

        return {
            'financials': financials,
            'balance_sheet': balance_sheet,
            'cash_flow': cash_flow
        }
    except Exception as e:
        st.error(f"Error fetching financial data for {symbol}: {str(e)}")
        return {}


def calculate_financial_ratios(info):
    """Calculate key financial ratios from company info"""
    ratios = {}

    try:
        # Valuation Ratios
        ratios['PE_Ratio'] = info.get('forwardPE', info.get('trailingPE', 'N/A'))
        ratios['PEG_Ratio'] = info.get('pegRatio', 'N/A')
        ratios['Price_to_Book'] = info.get('priceToBook', 'N/A')
        ratios['Price_to_Sales'] = info.get('priceToSalesTrailing12Months', 'N/A')
        ratios['EV_to_Revenue'] = info.get('enterpriseToRevenue', 'N/A')
        ratios['EV_to_EBITDA'] = info.get('enterpriseToEbitda', 'N/A')

        # Profitability Ratios
        ratios['Profit_Margin'] = info.get('profitMargins', 'N/A')
        ratios['Operating_Margin'] = info.get('operatingMargins', 'N/A')
        ratios['ROE'] = info.get('returnOnEquity', 'N/A')
        ratios['ROA'] = info.get('returnOnAssets', 'N/A')

        # Growth Ratios
        ratios['Revenue_Growth'] = info.get('revenueGrowth', 'N/A')
        ratios['Earnings_Growth'] = info.get('earningsGrowth', 'N/A')

        # Financial Health
        ratios['Current_Ratio'] = info.get('currentRatio', 'N/A')
        ratios['Quick_Ratio'] = info.get('quickRatio', 'N/A')
        ratios['Debt_to_Equity'] = info.get('debtToEquity', 'N/A')

        # Dividend Information
        ratios['Dividend_Yield'] = info.get('dividendYield', 'N/A')
        ratios['Payout_Ratio'] = info.get('payoutRatio', 'N/A')

    except Exception as e:
        st.error(f"Error calculating ratios: {str(e)}")

    return ratios


def get_valuation_assessment(pe_ratio, industry_avg_pe=20):
    """Assess valuation based on PE ratio"""
    try:
        pe = float(pe_ratio)
        if pe < industry_avg_pe * 0.8:
            return "Undervalued", "green"
        elif pe > industry_avg_pe * 1.2:
            return "Overvalued", "red"
        else:
            return "Fair Value", "orange"
    except:
        return "N/A", "gray"


def show_fundamental_analysis():
    """Show fundamental analysis interface"""
    st.header("📊 Fundamental Analysis")
    st.markdown("Comprehensive financial analysis and company metrics")

    companies = load_nifty500_companies()

    # Company selection
    col1, col2 = st.columns([2, 1])

    with col1:
        selected_company = st.selectbox(
            "Select Company for Fundamental Analysis:",
            options=list(companies.keys()),
            format_func=lambda x: f"{companies[x]} ({x})",
            key="fund_company_select"
        )

    with col2:
        analysis_view = st.selectbox(
            "Analysis View:",
            ["Company Overview", "Financial Ratios", "Financial Statements", "Peer Comparison"]
        )

    if selected_company:
        with st.spinner(f"Loading fundamental data for {companies[selected_company]}..."):
            company_info = fetch_company_info(selected_company)

            if company_info:
                if analysis_view == "Company Overview":
                    show_company_overview(company_info, companies[selected_company])
                elif analysis_view == "Financial Ratios":
                    show_financial_ratios(company_info, companies[selected_company])
                elif analysis_view == "Financial Statements":
                    show_financial_statements(selected_company, companies[selected_company])
                elif analysis_view == "Peer Comparison":
                    show_peer_comparison(selected_company, company_info, companies[selected_company])
            else:
                st.error("Unable to fetch company data. Please try another company.")


def show_company_overview(info, company_name):
    """Show company overview"""
    st.subheader(f"Company Overview - {company_name}")

    # Basic Information
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🏢 Basic Information")
        basic_info = {
            "Sector": info.get('sector', 'N/A'),
            "Industry": info.get('industry', 'N/A'),
            "Country": info.get('country', 'N/A'),
            "Website": info.get('website', 'N/A'),
            "Full Time Employees": f"{info.get('fullTimeEmployees', 'N/A'):,}" if info.get(
                'fullTimeEmployees') else 'N/A'
        }

        for key, value in basic_info.items():
            st.write(f"**{key}:** {value}")

    with col2:
        st.markdown("### 💰 Key Metrics")
        market_cap = info.get('marketCap', 0)
        if market_cap:
            market_cap_cr = market_cap / 10000000  # Convert to crores
            st.metric("Market Cap", f"₹{market_cap_cr:,.0f} Cr")

        enterprise_value = info.get('enterpriseValue', 0)
        if enterprise_value:
            ev_cr = enterprise_value / 10000000
            st.metric("Enterprise Value", f"₹{ev_cr:,.0f} Cr")

        shares_outstanding = info.get('sharesOutstanding', 0)
        if shares_outstanding:
            shares_cr = shares_outstanding / 10000000
            st.metric("Shares Outstanding", f"{shares_cr:.1f} Cr")

        float_shares = info.get('floatShares', 0)
        if float_shares:
            float_cr = float_shares / 10000000
            st.metric("Float Shares", f"{float_cr:.1f} Cr")

    # Business Summary
    st.markdown("### 📝 Business Summary")
    business_summary = info.get('longBusinessSummary', 'No business summary available.')
    st.write(business_summary)

    # Stock Performance Metrics
    st.markdown("### 📈 Stock Performance")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        current_price = info.get('currentPrice', info.get('regularMarketPrice', 0))
        st.metric("Current Price", f"₹{current_price:.2f}")

    with col2:
        day_high = info.get('dayHigh', 0)
        day_low = info.get('dayLow', 0)
        st.metric("Day Range", f"₹{day_low:.2f} - ₹{day_high:.2f}")

    with col3:
        week_52_high = info.get('fiftyTwoWeekHigh', 0)
        week_52_low = info.get('fiftyTwoWeekLow', 0)
        st.metric("52W Range", f"₹{week_52_low:.2f} - ₹{week_52_high:.2f}")

    with col4:
        avg_volume = info.get('averageVolume', 0)
        st.metric("Avg Volume", f"{avg_volume:,}")


def show_financial_ratios(info, company_name):
    """Show financial ratios analysis"""
    st.subheader(f"Financial Ratios - {company_name}")

    ratios = calculate_financial_ratios(info)

    # Valuation Ratios
    st.markdown("### 💰 Valuation Ratios")
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        pe_ratio = ratios.get('PE_Ratio', 'N/A')
        if pe_ratio != 'N/A':
            assessment, color = get_valuation_assessment(pe_ratio)
            st.metric("P/E Ratio", f"{pe_ratio:.2f}" if isinstance(pe_ratio, (int, float)) else pe_ratio)
            if color == "green":
                st.success(f"Assessment: {assessment}")
            elif color == "red":
                st.error(f"Assessment: {assessment}")
            else:
                st.info(f"Assessment: {assessment}")
        else:
            st.metric("P/E Ratio", "N/A")

    with col2:
        peg_ratio = ratios.get('PEG_Ratio', 'N/A')
        st.metric("PEG Ratio", f"{peg_ratio:.2f}" if isinstance(peg_ratio, (int, float)) else peg_ratio)

    with col3:
        pb_ratio = ratios.get('Price_to_Book', 'N/A')
        st.metric("P/B Ratio", f"{pb_ratio:.2f}" if isinstance(pb_ratio, (int, float)) else pb_ratio)

    with col4:
        ps_ratio = ratios.get('Price_to_Sales', 'N/A')
        st.metric("P/S Ratio", f"{ps_ratio:.2f}" if isinstance(ps_ratio, (int, float)) else ps_ratio)

    # Profitability Ratios
    st.markdown("### 📊 Profitability Ratios")
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        profit_margin = ratios.get('Profit_Margin', 'N/A')
        if isinstance(profit_margin, (int, float)):
            st.metric("Profit Margin", f"{profit_margin * 100:.2f}%")
        else:
            st.metric("Profit Margin", profit_margin)

    with col2:
        operating_margin = ratios.get('Operating_Margin', 'N/A')
        if isinstance(operating_margin, (int, float)):
            st.metric("Operating Margin", f"{operating_margin * 100:.2f}%")
        else:
            st.metric("Operating Margin", operating_margin)

    with col3:
        roe = ratios.get('ROE', 'N/A')
        if isinstance(roe, (int, float)):
            st.metric("ROE", f"{roe * 100:.2f}%")
        else:
            st.metric("ROE", roe)

    with col4:
        roa = ratios.get('ROA', 'N/A')
        if isinstance(roa, (int, float)):
            st.metric("ROA", f"{roa * 100:.2f}%")
        else:
            st.metric("ROA", roa)

    # Growth Ratios
    st.markdown("### 📈 Growth Ratios")
    col1, col2 = st.columns(2)

    with col1:
        revenue_growth = ratios.get('Revenue_Growth', 'N/A')
        if isinstance(revenue_growth, (int, float)):
            st.metric("Revenue Growth", f"{revenue_growth * 100:.2f}%")
        else:
            st.metric("Revenue Growth", revenue_growth)

    with col2:
        earnings_growth = ratios.get('Earnings_Growth', 'N/A')
        if isinstance(earnings_growth, (int, float)):
            st.metric("Earnings Growth", f"{earnings_growth * 100:.2f}%")
        else:
            st.metric("Earnings Growth", earnings_growth)

    # Financial Health
    st.markdown("### 🏥 Financial Health")
    col1, col2, col3 = st.columns(3)

    with col1:
        current_ratio = ratios.get('Current_Ratio', 'N/A')
        st.metric("Current Ratio", f"{current_ratio:.2f}" if isinstance(current_ratio, (int, float)) else current_ratio)
        if isinstance(current_ratio, (int, float)):
            if current_ratio > 2:
                st.success("Strong liquidity")
            elif current_ratio > 1:
                st.info("Adequate liquidity")
            else:
                st.warning("Potential liquidity concerns")

    with col2:
        debt_to_equity = ratios.get('Debt_to_Equity', 'N/A')
        st.metric("Debt to Equity",
                  f"{debt_to_equity:.2f}" if isinstance(debt_to_equity, (int, float)) else debt_to_equity)
        if isinstance(debt_to_equity, (int, float)):
            if debt_to_equity < 0.3:
                st.success("Conservative debt")
            elif debt_to_equity < 0.6:
                st.info("Moderate debt")
            else:
                st.warning("High debt levels")

    with col3:
        dividend_yield = ratios.get('Dividend_Yield', 'N/A')
        if isinstance(dividend_yield, (int, float)):
            st.metric("Dividend Yield", f"{dividend_yield * 100:.2f}%")
        else:
            st.metric("Dividend Yield", dividend_yield)

    # Ratio Visualization
    st.markdown("### 📊 Ratio Visualization")

    # Create a radar chart for key ratios
    categories = []
    values = []

    ratio_mapping = {
        'Profitability': profit_margin if isinstance(profit_margin, (int, float)) else 0,
        'Efficiency': roe if isinstance(roe, (int, float)) else 0,
        'Growth': revenue_growth if isinstance(revenue_growth, (int, float)) else 0,
        'Liquidity': current_ratio if isinstance(current_ratio, (int, float)) else 0,
    }

    for category, value in ratio_mapping.items():
        if value != 0:
            categories.append(category)
            # Normalize values for better visualization
            if category == 'Liquidity':
                values.append(min(value, 3) / 3 * 100)  # Cap at 3 for current ratio
            else:
                values.append(abs(value) * 100)  # Convert to percentage

    if categories and values:
        fig = go.Figure()

        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=categories,
            fill='toself',
            name=company_name
        ))

        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, max(values) if values else 100]
                )),
            showlegend=True,
            title="Financial Health Radar"
        )

        st.plotly_chart(fig, use_container_width=True)


def show_financial_statements(symbol, company_name):
    """Show financial statements"""
    st.subheader(f"Financial Statements - {company_name}")

    financial_data = fetch_financial_data(symbol)

    if financial_data:
        tab1, tab2, tab3 = st.tabs(["Income Statement", "Balance Sheet", "Cash Flow"])

        with tab1:
            if not financial_data['financials'].empty:
                st.markdown("#### Income Statement (Annual)")
                # Display latest 4 years
                income_df = financial_data['financials'].iloc[:, :4]
                st.dataframe(income_df)

                # Revenue trend
                if 'Total Revenue' in income_df.index:
                    revenue_data = income_df.loc['Total Revenue'].dropna()
                    fig = px.line(
                        x=revenue_data.index,
                        y=revenue_data.values,
                        title="Revenue Trend",
                        labels={'x': 'Year', 'y': 'Revenue (₹)'}
                    )
                    st.plotly_chart(fig, use_container_width=True)
            else:
                st.warning("Income statement data not available")

        with tab2:
            if not financial_data['balance_sheet'].empty:
                st.markdown("#### Balance Sheet (Annual)")
                balance_df = financial_data['balance_sheet'].iloc[:, :4]
                st.dataframe(balance_df)

                # Assets vs Liabilities
                if 'Total Assets' in balance_df.index and 'Total Liab' in balance_df.index:
                    latest_year = balance_df.columns[0]
                    assets = balance_df.loc['Total Assets', latest_year]
                    liabilities = balance_df.loc['Total Liab', latest_year]
                    equity = assets - liabilities

                    fig = go.Figure(data=[go.Pie(
                        labels=['Equity', 'Liabilities'],
                        values=[equity, liabilities],
                        title=f"Capital Structure ({latest_year})"
                    )])
                    st.plotly_chart(fig, use_container_width=True)
            else:
                st.warning("Balance sheet data not available")

        with tab3:
            if not financial_data['cash_flow'].empty:
                st.markdown("#### Cash Flow Statement (Annual)")
                cashflow_df = financial_data['cash_flow'].iloc[:, :4]
                st.dataframe(cashflow_df)

                # Cash flow trend
                if 'Total Cash From Operating Activities' in cashflow_df.index:
                    cf_data = cashflow_df.loc['Total Cash From Operating Activities'].dropna()
                    fig = px.bar(
                        x=cf_data.index,
                        y=cf_data.values,
                        title="Operating Cash Flow Trend",
                        labels={'x': 'Year', 'y': 'Cash Flow (₹)'}
                    )
                    st.plotly_chart(fig, use_container_width=True)
            else:
                st.warning("Cash flow data not available")
    else:
        st.error("Unable to fetch financial statements data")


def show_peer_comparison(symbol, company_info, company_name):
    """Show peer comparison"""
    st.subheader(f"Peer Comparison - {company_name}")

    # Define peer groups by sector
    peer_groups = {
        'Technology': ['TCS.NS', 'INFY.NS', 'WIPRO.NS', 'HCLTECH.NS'],
        'Banking': ['HDFCBANK.NS', 'ICICIBANK.NS', 'SBIN.NS', 'AXISBANK.NS', 'KOTAKBANK.NS'],
        'Consumer Goods': ['HINDUNILVR.NS', 'ITC.NS', 'NESTLEIND.NS', 'BRITANNIA.NS'],
        'Energy': ['RELIANCE.NS', 'ONGC.NS', 'IOC.NS', 'BPCL.NS'],
        'Automobile': ['MARUTI.NS', 'TATAMOTORS.NS', 'M&M.NS', 'BAJAJ-AUTO.NS']
    }

    sector = company_info.get('sector', '')
    peers = []

    # Find peers based on sector
    for group_name, group_peers in peer_groups.items():
        if symbol in group_peers:
            peers = [peer for peer in group_peers if peer != symbol]
            break

    if not peers:
        # If no specific peer group, use some default large caps
        peers = ['RELIANCE.NS', 'TCS.NS', 'HDFCBANK.NS']
        peers = [peer for peer in peers if peer != symbol]

    st.info(f"Comparing with sector peers: {', '.join(peers[:3])}")

    # Fetch peer data
    comparison_data = []
    comparison_data.append({
        'Company': company_name[:20],
        'Symbol': symbol,
        'PE_Ratio': company_info.get('forwardPE', company_info.get('trailingPE', 'N/A')),
        'Market_Cap': company_info.get('marketCap', 0),
        'ROE': company_info.get('returnOnEquity', 'N/A'),
        'Debt_to_Equity': company_info.get('debtToEquity', 'N/A'),
        'Dividend_Yield': company_info.get('dividendYield', 'N/A')
    })

    for peer in peers[:3]:  # Limit to 3 peers to avoid too many API calls
        try:
            peer_info = fetch_company_info(peer)
            if peer_info:
                comparison_data.append({
                    'Company': peer_info.get('shortName', peer)[:20],
                    'Symbol': peer,
                    'PE_Ratio': peer_info.get('forwardPE', peer_info.get('trailingPE', 'N/A')),
                    'Market_Cap': peer_info.get('marketCap', 0),
                    'ROE': peer_info.get('returnOnEquity', 'N/A'),
                    'Debt_to_Equity': peer_info.get('debtToEquity', 'N/A'),
                    'Dividend_Yield': peer_info.get('dividendYield', 'N/A')
                })
        except:
            continue

    if len(comparison_data) > 1:
        df = pd.DataFrame(comparison_data)

        # Display comparison table
        st.markdown("#### Key Metrics Comparison")

        # Format the dataframe for display
        display_df = df.copy()
        for col in ['PE_Ratio', 'ROE', 'Debt_to_Equity', 'Dividend_Yield']:
            display_df[col] = display_df[col].apply(
                lambda x: f"{x:.2f}" if isinstance(x, (int, float)) and x != 'N/A' else 'N/A'
            )

        display_df['Market_Cap'] = display_df['Market_Cap'].apply(
            lambda x: f"₹{x / 10000000:,.0f} Cr" if x > 0 else 'N/A'
        )

        st.dataframe(display_df.set_index('Company'), use_container_width=True)

        # Visualize comparisons
        col1, col2 = st.columns(2)

        with col1:
            # PE Ratio comparison
            pe_data = df[df['PE_Ratio'] != 'N/A'].copy()
            if not pe_data.empty:
                pe_data['PE_Ratio'] = pd.to_numeric(pe_data['PE_Ratio'], errors='coerce')
                pe_data = pe_data.dropna(subset=['PE_Ratio'])

                if not pe_data.empty:
                    fig = px.bar(
                        pe_data,
                        x='Company',
                        y='PE_Ratio',
                        title="P/E Ratio Comparison",
                        color='Company'
                    )
                    fig.update_layout(showlegend=False)
                    st.plotly_chart(fig, use_container_width=True)

        with col2:
            # Market Cap comparison
            market_cap_data = df[df['Market_Cap'] > 0].copy()
            if not market_cap_data.empty:
                market_cap_data['Market_Cap_Cr'] = market_cap_data['Market_Cap'] / 10000000

                fig = px.bar(
                    market_cap_data,
                    x='Company',
                    y='Market_Cap_Cr',
                    title="Market Cap Comparison (₹ Cr)",
                    color='Company'
                )
                fig.update_layout(showlegend=False)
                st.plotly_chart(fig, use_container_width=True)

        # ROE comparison
        roe_data = df[df['ROE'] != 'N/A'].copy()
        if not roe_data.empty:
            roe_data['ROE'] = pd.to_numeric(roe_data['ROE'], errors='coerce')
            roe_data = roe_data.dropna(subset=['ROE'])

            if not roe_data.empty:
                roe_data['ROE_Percent'] = roe_data['ROE'] * 100
                fig = px.scatter(
                    roe_data,
                    x='Company',
                    y='ROE_Percent',
                    size='Market_Cap',
                    title="Return on Equity Comparison (%)",
                    color='Company'
                )
                fig.update_layout(showlegend=False)
                st.plotly_chart(fig, use_container_width=True)

        # Summary insights
        st.markdown("#### Comparison Insights")

        # PE Ratio insights
        if not pe_data.empty:
            company_pe = pe_data[pe_data['Symbol'] == symbol]['PE_Ratio'].iloc[0]
            avg_peer_pe = pe_data[pe_data['Symbol'] != symbol]['PE_Ratio'].mean()

            if company_pe < avg_peer_pe:
                st.success(
                    f"📊 **Valuation**: {company_name} trades at a lower P/E ({company_pe:.1f}) compared to peer average ({avg_peer_pe:.1f})")
            else:
                st.warning(
                    f"📊 **Valuation**: {company_name} trades at a higher P/E ({company_pe:.1f}) compared to peer average ({avg_peer_pe:.1f})")

        # Market Cap insights
        if not market_cap_data.empty:
            company_mcap = market_cap_data[market_cap_data['Symbol'] == symbol]['Market_Cap_Cr'].iloc[0]
            rank = (market_cap_data['Market_Cap_Cr'] > company_mcap).sum() + 1
            total = len(market_cap_data)
            st.info(
                f"💰 **Size**: {company_name} ranks #{rank} out of {total} companies by market cap (₹{company_mcap:,.0f} Cr)")

        # ROE insights
        if not roe_data.empty:
            company_roe = roe_data[roe_data['Symbol'] == symbol]['ROE_Percent'].iloc[0]
            avg_peer_roe = roe_data[roe_data['Symbol'] != symbol]['ROE_Percent'].mean()

            if company_roe > avg_peer_roe:
                st.success(
                    f"📈 **Profitability**: {company_name} shows higher ROE ({company_roe:.1f}%) vs peer average ({avg_peer_roe:.1f}%)")
            else:
                st.warning(
                    f"📈 **Profitability**: {company_name} shows lower ROE ({company_roe:.1f}%) vs peer average ({avg_peer_roe:.1f}%)")

    else:
        st.warning("Unable to fetch peer comparison data. Please try again later.")