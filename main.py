from csv_to_es import CsvToEs
from sentiment_calculater import Sentiment
from update_from_list import Update


a = CsvToEs('tweets.csv','tweets')

b = Sentiment()

a.create_map({'TweetID':'long','CreateDate':'keyword'
              ,'Antisemitic':'long','text':'text'})

a.input_data()

b.add_sentiment(a.es,a.index)

c = Update(a.es,a.index)

c.update_es_weapons(c.txt_to_lst('weapon_list.txt'))

query = {
    'query':{
        'bool':{
            'should':[
                {'term':{'Antisemitic':0}},
                {'term':{'sentiment':'Neutral'}},
                {'term': {'sentiment': 'Positive'}},
                {
                    'script':
                        {
                            'lang':'painless',
                            'source':'ctx._source.weapons.size()==0'
                        }
                }
            ],
            'minimum_should_match':1
        }
    }
}

a.es.delete_by_query(index=a.index,body=query)