import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from elasticsearch.helpers import scan

class Sentiment:
    def __init__(self):
        nltk.download('vader_lexicon')

    def sentiment(self,tweet_text):
        score = SentimentIntensityAnalyzer().polarity_scores(tweet_text)
        if score['compound'] > 0.5:
            return 'Positive'
        elif score['compound'] < -0.5:
            return 'Negative'
        else:
            return 'Neutral'

    def add_sentiment(self,es,index):
        query = {'query': {'match_all': {} } }
        for doc in scan(es,query=query,index=index):
            id = doc['_id']
            source = doc['_source']
            if 'text' in source:
                sentiment = self.sentiment(source['text'])
                es.update(index=index,id=id,body={'doc':{'sentiment':sentiment}})



