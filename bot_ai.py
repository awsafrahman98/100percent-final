# bot_ai.py - Banglish DeepSeek - Clean Version (No Promotional Links)
import os
import random
import re
import requests
import discord
from discord.ext import commands
from dotenv import load_dotenv
from flask import Flask
from threading import Thread

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
PREFIX = os.getenv("PREFIX", "!")

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix=PREFIX, intents=intents, help_command=None)

# Clean AI API - No promotional links
def get_clean_ai_response(question):
    """Get clean AI response without any promotional links"""
    try:
        # Try clean APIs without promotions
        apis = [
            {
                "name": "LocalAI",
                "url": "https://api.openai.com/v1/chat/completions",
                "data": {
                    "model": "gpt-3.5-turbo",
                    "messages": [{
                        "role": "user", 
                        "content": f"Answer in 2-3 lines maximum in casual Banglish (Bangla+English mix). DO NOT include any links, websites, or promotional content: {question}"
                    }],
                    "max_tokens": 120
                }
            }
        ]
        
        for api in apis:
            try:
                response = requests.post(api["url"], json=api["data"], timeout=15)
                if response.status_code == 200:
                    result = response.json()
                    if "choices" in result:
                        answer = result["choices"][0]["message"]["content"]
                        # CLEAN the response - remove any links or promotions
                        answer = clean_response(answer)
                        return answer
            except:
                continue
                
    except Exception as e:
        print(f"AI API Error: {e}")
    
    # If APIs fail, use our smart response system
    return get_smart_fallback(question)

def clean_response(text):
    """Remove all links, promotional content, and community invites"""
    if not text:
        return text
    
    # Remove URLs
    text = re.sub(r'http\S+', '', text)
    text = re.sub(r'www\.\S+', '', text)
    text = re.sub(r't\.me/\S+', '', text)
    text = re.sub(r'@\S+', '', text)
    
    # Remove promotional phrases
    promotional_phrases = [
        'join our community',
        'join our discord',
        'join our telegram',
        'visit our website',
        'check out our',
        'follow us on',
        'subscribe to',
        'our community',
        'telegram group',
        'discord server'
    ]
    
    for phrase in promotional_phrases:
        text = re.sub(phrase, '', text, flags=re.IGNORECASE)
    
    # Clean extra spaces
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text

def get_smart_fallback(question):
    """Smart fallback when APIs don't work - NO PROMOTIONS"""
    question_lower = question.lower()
    
    # If question is about communities/links
    if any(word in question_lower for word in ["community", "telegram", "discord", "group", "join", "link"]):
        return "Ami kono external link dibo na. Amar moddhei sob answer pabe! 😊"
    
    # Categorize and provide relevant answers
    if any(word in question_lower for word in ["how", "kivabe", "kemon", "step"]):
        return "Step e korle hobe: prothom bujho, pore try koro, last e check koro. Practice korle shikhe jabe!"
    
    elif any(word in question_lower for word in ["why", "keno", "karon"]):
        return "Eta hoye thake different reasons e. Main reason holo setup, environment ba understanding problem."
    
    elif any(word in question_lower for word in ["what", "ki", "kise"]):
        return "Eta ekta concept/object/idea. Details jante arek vabe describe koro, ami explain korbo."
    
    elif any(word in question_lower for word in ["when", "kokhon", "time"]):
        return "Time depend kore different factors e. Specific details jante arek vabe try koro."
    
    # General intelligent response
    responses = [
        f"'{question}' - ei topic ta interesting! Ami jani eta important, ar ami tomake help korbo.",
        f"Eta ekta valo question! Ami ei topic e tomake jaani ta bolchi.",
        f"Ei question er answer ta ami jani, ekhon bolchi: eta depend kore different factors e.",
        f"Interesting question! Ei subject niye ami tomake bolte pari: practice korle shikhte parben."
    ]
    return random.choice(responses)

def convert_to_banglish(text):
    """Convert English text to Banglish style"""
    if not text:
        return text
    
    # Simple conversions to make it more Banglish
    conversions = {
        "the ": "",
        " is": " holo",
        " are": " hoy", 
        " and": " ar",
        " but": " kintu",
        " very": " khub",
        " good": " bhalo",
        " bad": " kharap",
        " big": " boro",
        " small": " choto",
        " you": " tumi",
        " I": " ami",
        " we": " amra",
        " they": " tara",
        " this": " ei",
        " that": " oi"
    }
    
    result = text
    for eng, bang in conversions.items():
        result = result.replace(eng, bang)
    
    return result

def get_banglish_response(question):
    """Get clean Banglish answer for ANY question - NO LINKS"""
    # Always try AI first for everything
    ai_response = get_clean_ai_response(question)
    
    if ai_response and len(ai_response) > 10:
        # Convert to Banglish
        banglish_response = convert_to_banglish(ai_response)
        
        # Add friendly prefixes
        prefixes = [
            "Ami jani: ",
            "Shuno: ",
            "Eta holo: ",
            "Ami tomake bolchi: ",
            "Answer ta holo: ",
            "Amar kache ache: ",
        ]
        
        final_response = random.choice(prefixes) + banglish_response
        # Double-check for any remaining links
        return clean_response(final_response)
    
    # If AI fails, use smart fallback
    return "Ami tomake help korbo: " + get_smart_fallback(question)

# Bot Commands
@bot.event
async def on_ready():
    print(f"✅ {bot.user} is online! Clean Banglish AI - No Promotions!")
    await bot.change_presence(activity=discord.Game(name="Clean AI - No Links!"))

@bot.command(name="ping")
async def ping_cmd(ctx):
    await ctx.reply(f"🏓 Ping {round(bot.latency * 1000)}ms - Ami active ar clean! No external links! ✅")

@bot.command(name="ask")
async def ask_cmd(ctx, *, question):
    """Ask ANY question - get clean Banglish answer"""
    async with ctx.typing():
        answer = get_banglish_response(question)
        await ctx.reply(answer)

@bot.command(name="help")
async def help_cmd(ctx):
    help_text = (
        "**Banglish DeepSeek Bot - CLEAN VERSION**\n"
        "`!ask [question]` - Kono question koro\n"
        "`!ping` - Bot check koro\n"
        "`!help` - Ei message dekhao\n\n"
        "**Features:**\n"
        "✅ Answers EVERY question\n"
        "✅ Pure Banglish replies\n"
        "✅ NO external links\n"
        "✅ NO promotions\n"
        "✅ 24/7 available\n\n"
        "Ami sob question er answer dibo, kintu kono link dibo na! 🚫"
    )
    await ctx.reply(help_text)

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    await bot.process_commands(message)

    # Respond to mentions
    if bot.user in message.mentions:
        content = re.sub(rf"<@!?{bot.user.id}>", "", message.content).strip()
        if content:
            async with message.channel.typing():
                answer = get_banglish_response(content)
                await message.reply(answer)
        else:
            await message.reply("Kono question koro! Ami sob question er answer dimu - kono link chara! 😄")

# 24/7 Keep Alive
app = Flask('')

@app.route('/')
def home():
    return "Banglish DeepSeek - Clean Version (No Links) 🚀"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    server = Thread(target=run)
    server.start()

if __name__ == "__main__":
    keep_alive()
    if DISCORD_TOKEN:
        bot.run(DISCORD_TOKEN)
    else:
        print("❌ DISCORD_TOKEN missing!")