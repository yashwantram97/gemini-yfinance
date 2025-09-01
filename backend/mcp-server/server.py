#!/usr/bin/env python3
"""
Stock Market MCP Server using yfinance
"""
import asyncio
import yfinance as yf
from mcp.server import FastMCP

# Create the MCP server
app = FastMCP("stock-market-server")

@app.tool()
async def get_stock_info(symbol: str) -> str:
    """Get comprehensive stock information including price, market cap, and key metrics."""
    try:
        stock = yf.Ticker(symbol.upper())

        # Get basic info
        info = stock.info

        if not info:
            return f"Could not find stock information for symbol: {symbol}"

        # Format the response
        response = f"""
📈 **{symbol.upper()} - {info.get('longName', 'N/A')}**

💰 **Current Price:** ${info.get('currentPrice', 'N/A')}
📊 **Market Cap:** ${info.get('marketCap', 'N/A'):,.0f}
🏢 **Sector:** {info.get('sector', 'N/A')}
🌍 **Industry:** {info.get('industry', 'N/A')}

📈 **Trading Info:**
• Previous Close: ${info.get('previousClose', 'N/A')}
• Open: ${info.get('open', 'N/A')}
• Day High: ${info.get('dayHigh', 'N/A')}
• Day Low: ${info.get('dayLow', 'N/A')}
• Volume: {info.get('volume', 'N/A'):,}

💡 **Key Metrics:**
• P/E Ratio: {info.get('trailingPE', 'N/A')}
• EPS: ${info.get('trailingEps', 'N/A')}
• Dividend Yield: {info.get('dividendYield', 'N/A')}

📝 **Business Summary:**
{info.get('longBusinessSummary', 'N/A')[:300]}...
"""

        return response

    except Exception as e:
        return f"Error fetching stock info for {symbol}: {str(e)}"

@app.tool()
async def get_stock_news(symbol: str, max_news: int = 3) -> str:
    """Get recent news articles for a stock symbol."""
    try:
        stock = yf.Ticker(symbol.upper())
        news = stock.news[:max_news]  # Get latest news

        if not news:
            return f"No recent news found for {symbol}"

        response = f"📰 **Recent News for {symbol.upper()}**\n\n"

        for i, article in enumerate(news, 1):
            response += f"**{i}. {article.get('title', 'N/A')}**\n"
            response += f"📅 {article.get('publisher', 'N/A')} • {article.get('type', 'N/A')}\n"

            # Add summary if available
            if 'summary' in article and article['summary']:
                response += f"📝 {article['summary'][:150]}...\n"

            response += f"🔗 {article.get('link', 'N/A')}\n\n"

        return response

    except Exception as e:
        return f"Error fetching news for {symbol}: {str(e)}"

@app.tool()
async def search_stocks(query: str) -> str:
    """Search for stocks by symbol or company name."""
    try:
        # Search for stocks
        results = yf.Search(query, max_results=5)

        if not results or not hasattr(results, 'quotes'):
            return f"No stocks found for query: {query}"

        response = f"🔍 **Search Results for '{query}'**\n\n"

        for quote in results.quotes[:5]:
            symbol = quote.get('symbol', 'N/A')
            name = quote.get('shortname') or quote.get('longname', 'N/A')
            exchange = quote.get('exchange', 'N/A')
            type_display = quote.get('typeDisp', 'N/A')

            response += f"📊 **{symbol}** - {name}\n"
            response += f"🏛️ Exchange: {exchange} • Type: {type_display}\n\n"

        return response

    except Exception as e:
        return f"Error searching for stocks: {str(e)}"

@app.tool()
async def get_price_history(symbol: str, period: str = "1mo") -> str:
    """Get historical price data for a stock."""
    try:
        stock = yf.Ticker(symbol.upper())

        # Get historical data
        hist = stock.history(period=period)

        if hist.empty:
            return f"No historical data found for {symbol}"

        latest = hist.iloc[-1]
        previous = hist.iloc[-2] if len(hist) > 1 else latest

        # Calculate simple metrics
        price_change = latest['Close'] - previous['Close']
        percent_change = (price_change / previous['Close']) * 100 if previous['Close'] != 0 else 0

        response = f"""
📊 **{symbol.upper()} Price History ({period})**

💰 **Latest Price:** ${latest['Close']:.2f}
📈 **Change:** ${price_change:.2f} ({percent_change:+.2f}%)

📊 **Period Stats:**
• High: ${hist['High'].max():.2f}
• Low: ${hist['Low'].min():.2f}
• Average: ${hist['Close'].mean():.2f}
• Volume: {hist['Volume'].mean():,.0f} (avg)

📅 **Period:** {hist.index[0].strftime('%Y-%m-%d')} to {hist.index[-1].strftime('%Y-%m-%d')}
"""

        return response

    except Exception as e:
        return f"Error fetching price history for {symbol}: {str(e)}"

@app.tool()
async def get_investment_advice(symbol: str) -> str:
    """Get basic investment analysis and advice for a stock."""
    try:
        stock = yf.Ticker(symbol.upper())
        info = stock.info

        if not info:
            return f"Could not find information for {symbol}"

        # Get basic financials
        pe_ratio = info.get('trailingPE', 'N/A')
        eps = info.get('trailingEps', 'N/A')
        market_cap = info.get('marketCap', 'N/A')
        sector = info.get('sector', 'N/A')
        dividend_yield = info.get('dividendYield', 'N/A')

        # Simple analysis
        analysis = []

        if pe_ratio != 'N/A' and isinstance(pe_ratio, (int, float)):
            if pe_ratio < 15:
                analysis.append("✅ Attractive P/E ratio (potentially undervalued)")
            elif pe_ratio > 30:
                analysis.append("⚠️ High P/E ratio (potentially overvalued)")
            else:
                analysis.append("🟡 Moderate P/E ratio")

        if dividend_yield != 'N/A' and isinstance(dividend_yield, (int, float)):
            if dividend_yield > 0.03:  # 3%
                analysis.append("✅ Good dividend yield")
            elif dividend_yield > 0.01:  # 1%
                analysis.append("🟡 Moderate dividend yield")

        if market_cap != 'N/A' and isinstance(market_cap, (int, float)):
            if market_cap > 10000000000:  # $10B
                analysis.append("🏢 Large-cap stock (more stable)")
            elif market_cap > 2000000000:  # $2B
                analysis.append("🏭 Mid-cap stock")
            else:
                analysis.append("🚀 Small-cap stock (higher risk/higher potential)")

        # Format market cap safely
        market_cap_display = "N/A"
        if market_cap != 'N/A' and isinstance(market_cap, (int, float)):
            market_cap_display = f"${market_cap:,.0f} ({market_cap/1000000000:.1f}B)"

        # Format dividend yield safely
        dividend_display = "N/A"
        if dividend_yield != 'N/A' and isinstance(dividend_yield, (int, float)):
            dividend_display = f"{dividend_yield:.1%}"

        response = f"""
🎯 **Investment Analysis for {symbol.upper()}**

🏢 **Company:** {info.get('longName', 'N/A')}
🌍 **Sector:** {sector}

📊 **Key Metrics:**
• P/E Ratio: {pe_ratio}
• EPS: ${eps}
• Market Cap: {market_cap_display}
• Dividend Yield: {dividend_display}

🔍 **Analysis:**
""" + "\n".join(analysis) + """

⚠️ **Disclaimer:** This is basic analysis only. Always do thorough research and consult financial advisors before making investment decisions.
"""

        return response

    except Exception as e:
        return f"Error analyzing {symbol}: {str(e)}"

if __name__ == "__main__":
    # Run the server using stdio transport
    asyncio.run(app.run_stdio_async())
