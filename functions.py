import logging
import re
from datetime import datetime
import httpx
from zoneinfo import ZoneInfo
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters, CallbackQueryHandler

logging.basicConfig(level=logging.INFO)
#Settings
TTL = 60
coinCache = {}
COINADDRESS = {
    "COIN_BTC" : "coingecko:bitcoin",
    "COIN_ETH" : "coingecko:ethereum",
    "COIN_SOL" : "coingecko:solana",
    "COIN_BNB" : "coingecko:binancecoin"
    }

def getAPIKey():
    with open("api_key") as file:
        return file.read().strip()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    menu = InlineKeyboardMarkup([
        [InlineKeyboardButton("Retrieve price of coins!", callback_data='CHOICE_coin')],
                                 ]) # to be expanded
    
    await update.message.reply_text("Shortcuts:\n- Type 'price' to directly to retrieving the price of a coin\n\nWhat would you like me to do?", reply_markup=menu)

async def startChoiceHandler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    followUp = {
        "CHOICE_coin" : chooseCoin
        }
    
    query = update.callback_query
    await query.answer()
    await followUp[query.data](update, context)

async def chooseCoin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    menu = InlineKeyboardMarkup([
        [InlineKeyboardButton("BTC", callback_data='COIN_BTC')],
        [InlineKeyboardButton("ETH", callback_data='COIN_ETH')],
        [InlineKeyboardButton("SOL", callback_data='COIN_SOL')],
        [InlineKeyboardButton("BNB", callback_data='COIN_BNB')]
                                 ]) #to be expanded
    if update.message == None:
        await update.callback_query.edit_message_text("What price would you like me to retrieve?", reply_markup=menu)
    else:
        await update.message.reply_text("What price would you like me to retrieve?", reply_markup=menu)

async def choiceCoin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    currentTime = datetime.now().timestamp()
    print(f"{coinCache =}")
    
    if query.data in coinCache:
        price, timestamp = coinCache[query.data]
        if currentTime - timestamp < TTL:
            await coinPriceReply(update, context, price, timestamp, "Cached", query.data)
            return

    coinAddress = COINADDRESS[query.data]
    data = await priceAPICaller(coinAddress)
    price, timestamp = data['coins'][coinAddress]['price'], data['coins'][coinAddress]['timestamp']
    coinCache[query.data] = (price, timestamp)
    await coinPriceReply(update, context, price, timestamp, "Fresh", query.data)
    return
    
async def priceAPICaller(address:str):
    URL = "https://coins.llama.fi/prices/current/"
    async with httpx.AsyncClient() as client: 
        response = await client.get(URL + address)
        data = response.json()
        return data
            
async def coinPriceReply(update: Update, context: ContextTypes.DEFAULT_TYPE, price:int|float, timestamp:int, source:str, symbol:str):
    sgt_time = datetime.fromtimestamp(timestamp, tz=ZoneInfo("Asia/Singapore"))
    await update.callback_query.edit_message_text(f"The price of {symbol[5:]} is {round(price,2)} USD.\n\n Time fetched:  {sgt_time.strftime('%S:%M:%H   %Y-%m-%d ')}\nSauce:  {source}")

if __name__ == '__main__':
    app = ApplicationBuilder().token(getAPIKey()).build()

    app.add_handler(CommandHandler('start', start))
    app.add_handler(CallbackQueryHandler(startChoiceHandler, pattern="^CHOICE_"))
    app.add_handler(CallbackQueryHandler(choiceCoin, pattern="^COIN_"))
    app.add_handler(MessageHandler(filters.Regex(re.compile(r'^price$', re.IGNORECASE)), chooseCoin))
    print("Ping-pong bot is running...")
    app.run_polling()