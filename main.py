from flask import Flask, request, jsonify
import discord
from discord.ext import commands
import random
import string

app = Flask(__name__)
# This dictionary acts as our database
merch_codes = {} 

# --- DISCORD BOT PART ---
bot = commands.Bot(command_prefix="!", intents=discord.Intents.all())

@bot.command()
async def gen(ctx, pet_name: str):
    # Create code like STAR-A1B2-C3D4
    code = "STAR-" + ''.join(random.choices(string.ascii_uppercase + string.digits, k=4)) + "-" + ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))
    
    # Save to our database
    merch_codes[code] = pet_name
    await ctx.send(f"✅ **Code Created!**\nCode: `{code}`\nReward: **{pet_name}**")

# --- ROBLOX API PART ---
@app.route('/check_code', methods=['GET'])
def check_code():
    code = request.args.get('code')
    if code in merch_codes:
        pet = merch_codes[code]
        del merch_codes[code] # Delete so it's single-use
        return jsonify({"success": True, "pet": pet})
    return jsonify({"success": False})

# Run the Bot and the API
import threading
threading.Thread(target=lambda: app.run(host='0.0.0.0', port=8080)).start()
bot.run("YOUR_DISCORD_BOT_TOKEN")
