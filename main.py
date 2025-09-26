# https://jsonviewer.stack.hu/ - json viewer link
# https://newsapi.org/docs - news update link
# https://www.alphavantage.co/ - main link to get the api key for stock market value updates
# https://www.alphavantage.co/documentation/ - stock daily update documentation link
# https://console.twilio.com/?frameUrl=%2Fconsole%3Fx-target-region%3Dus1 - to get the twilio number
import os
import requests
from twilio.rest import Client

STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"
TWILIO_ACCOUNT_SID= "YOUR TWILIO ACCOUNT ID"
TWILIO_AUTH_TOKEN="AUTH TOKEN"

TWILIO_SID = os.environ.get("TWILIO_ACCOUNT_SID")
TWILIO_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN")

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"


stock_api_key="437OPBEACEJHZNH4" # https://www.alphavantage.co/support/#api-key - getting api key through this link
news_api_key="41120f4250ec4cee9a304a5aca74171c"

## STEP 1: Use https://www.alphavantage.co/documentation/#daily

# Get yesterday's closing stock price. Hint: You can perform list comprehensions on Python dictionaries. e.g. [new_value for (key, value) in dictionary.items()]
stock_params={
    "function":"TIME_SERIES_DAILY",
    "symbol":STOCK_NAME,
    "apikey":stock_api_key,
}

response=requests.get(STOCK_ENDPOINT,params=stock_params)
data=response.json()["Time Series (Daily)"]
print(data)
data_list=[value for (key,value) in data.items()]
yesterday_data = data_list[0]
yesterday_closing_price=yesterday_data["4. close"]
print("yesterday price : ",yesterday_closing_price)

# Get the day before yesterday's closing stock price
day_before_yesterday_data = data_list[1]
day_before_yesterday_closing_price = day_before_yesterday_data["4. close"]
print("day before yesterday price: ",day_before_yesterday_closing_price)


# Find the positive difference between 1 and 2. e.g. 40 - 20 = -20, but the positive difference is 20. Hint: https://www.w3schools.com/python/ref_func_abs.asp
difference=float(yesterday_closing_price)-float(day_before_yesterday_closing_price)
print(difference)
up_down=None
if difference>0:
    up_down="🔺"
else:
    up_down="🔻"

# Work out the percentage difference in price between closing price yesterday and closing price the day before yesterday.
diff_percentage=round((difference / float(yesterday_closing_price))*100)
print(diff_percentage)

## STEP 2: https://newsapi.org/
# Instead of printing ("Get News"), actually get the first 3 news pieces for the COMPANY_NAME.

#- Instead of printing ("Get News"), use the News API to get articles related to the COMPANY_NAME.
if abs(diff_percentage)>0:
    news_params={
        "apiKey":news_api_key,
        "qInTitle":COMPANY_NAME,

    }
    news_response=requests.get(NEWS_ENDPOINT,params=news_params)
    article=news_response.json()["articles"]

# - Use Python slice operator to create a list that contains the first 3 articles. Hint: https://stackoverflow.com/questions/509211/understanding-slice-notation

    three_artice= article[:3]
    print(three_artice)

## STEP 3: Use twilio.com/docs/sms/quickstart/python
#to send a separate message with each article's title and description to your phone number.

    formatted_article = [f"{STOCK_NAME}: {up_down}{diff_percentage}%\nHeadline: {article['title']}. \nBrief: {article['description']} " for article in three_artice]

    # - Create a new list of the first 3 article's headline and description using list comprehension.

# Send each article as a separate message via Twilio.
# https://console.twilio.com/ - get your twilio sid from this link
#     client=Client(TWILIO_SID,TWILIO_TOKEN)
#
#     for article_text in formatted_article:
#         message = client.messages.create(
#             body=article_text,
#             from_="+17756409227",  # Twilio verified number
#             to="+917397372273"  # Recipient's number in E.164 format
#         )


#Optional  Format the message like this:
"""
TSLA: 🔺2%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?.
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
or
"TSLA: 🔻5%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?.
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
"""

