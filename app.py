from flask import Flask, jsonify
import requests
import json

from flask import Flask, request
from linebot import LineBotApi
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage
from linebot.v3.webhook import WebhookHandler
from linebot.v3.messaging import MessagingApi, Configuration, ApiClient


app = Flask(__name__)

CHANNEL_ACCESS_TOKEN = "ML3O7hmJhWPrgCh8qIEtyfo6O2aWOwBJyEV3c1WfmZCIBCfuujga0Z61dgaUYJ5LC61BvoMx5e6NCNMx9T2iy5YRebcvGJtItJ9WJRcOFojVt6dtBvPK/LnIEwNFdbLRnk9sijRqxwZ8JTaOtoxNtgdB04t89/1O/w1cDnyilFU="
USER_ID = "Uea447eaf26f729bbbe6ee699467b7a35"
configuration = Configuration(access_token=CHANNEL_ACCESS_TOKEN)
api_client = ApiClient(configuration)
line_bot_api = MessagingApi(api_client)
handler = WebhookHandler('4793e1e879c9d2246343bdc8159ef0af')
CHANNEL_SECRET = "4793e1e879c9d2246343bdc8159ef0af"

@app.route("/callback", methods=['POST'])
def send_flex():
    flex_message = {
        "type": "flex",
        "altText": "Flex Image Cards",
        "contents": {
            "type": "carousel",
            "contents": [
                {
                    "type": "bubble",
                    "hero": {
                        "type": "image",
                        "url": "https://amphawa-hosting.s3.ap-southeast-1.amazonaws.com/TEST+Broadcasting+line+api/1.png",
                        "size": "full",
                        "aspectMode": "cover",
                        "aspectRatio": "4:5",
                        "action": {"type": "uri", "uri": "https://www.brilliantmillion.com/"}
                    },
                    
                },
                {
                    "type": "bubble",
                    "hero": {
                        "type": "image",
                        "url": "https://amphawa-hosting.s3.ap-southeast-1.amazonaws.com/TEST+Broadcasting+line+api/2.png",
                        "size": "full",
                        "aspectMode": "cover",
                        "aspectRatio": "4:5",
                        "action": {"type": "uri", "uri": "https://www.brilliantmillion.com/"}
                    }
                },
                {
                    "type": "bubble",
                    "hero": {
                        "type": "image",
                        "url": "https://amphawa-hosting.s3.ap-southeast-1.amazonaws.com/TEST+Broadcasting+line+api/3.png",
                        "size": "full",
                        "aspectMode": "cover",
                        "aspectRatio": "4:5",
                        "action": {"type": "uri", "uri": "https://www.brilliantmillion.com/"}
                    }
                },
                {
                    "type": "bubble",
                    "hero": {
                        "type": "image",
                        "url": "https://amphawa-hosting.s3.ap-southeast-1.amazonaws.com/TEST+Broadcasting+line+api/4.png",
                        "size": "full",
                        "aspectMode": "cover",
                        "aspectRatio": "4:5",
                        "action": {"type": "uri", "uri": "https://www.brilliantmillion.com/"}
                    }
                }
            ]
        }
    }

    text_message = {
        "type": "text",
        "text": "Hello, this is a test message from the LINE API demo.",
        "previewText": "Test message from the LINE API demo."
    }

    vdo_message = {
        "type": "video",
        "originalContentUrl": "https://amphawa-hosting.s3.ap-southeast-1.amazonaws.com/TEST+Broadcasting+line+api/vdo.mp4",
        "previewImageUrl": "https://amphawa-hosting.s3.ap-southeast-1.amazonaws.com/TEST+Broadcasting+line+api/preview.png"
    }

    messages_to_send = [text_message, vdo_message, flex_message]

    headers = {
        "Content-Type": "application/json",
        "Authorization": "Bearer " + CHANNEL_ACCESS_TOKEN
    }

    body = {
        "to": USER_ID,
        "messages": messages_to_send
    }

    r = requests.post("https://api.line.me/v2/bot/message/push", json=body, headers=headers)

    if r.status_code == 200:
        return jsonify({"status": "ok", "message": "ส่ง Flex Message เรียบร้อย"})
    else:
        return jsonify({"status": "error", "detail": r.text}), r.status_code


def callback():
    body = request.get_data(as_text=True)
    
    signature = request.headers['X-Line-Signature']
    
    try:
        handler.handle(body, signature)
    except InvalidSignatureError:
        print("Invalid signature. Please check your channel access token/secret.")
        return 'Invalid signature', 400
    
    return 'OK'

@handler.add(MessageEvent, message=TextMessage)
def handle_text_message(event):
    print("User sent: {event.message.text}")
    
    line_bot_api.reply_message(
        reply_token=event.reply_token,
        messages=TextMessage(text=event.message.text)
    )


if __name__ == "__main__":
    app.run(port=3000, debug=True)
