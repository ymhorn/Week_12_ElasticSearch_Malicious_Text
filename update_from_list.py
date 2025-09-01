from elasticsearch import Elasticsearch

class Update:
    def __init__(self,es,index):
        self.es = es
        self.index = index

    def txt_to_lst(self,path):
        lst = []
        with open(path,'r') as txt:
            for item in txt:
                lst.append(item.strip('\n'))
        return lst

    def update_es_weapons(self,lst_to_add_from):
        query = {
            'script':{
                'lang':'painless',
                'source':'''
                if(ctx._source.weapons == null)
                    {ctx._source.weapons = [];}
                for (weapon in params.weapons)
                    {if (ctx._source.text.contains(weapon))
                        {if (!ctx._source.weapons.contains(weapon))
                            {ctx._source.weapons.add(weapon);}}}
                ''',
                'params':{
                    'weapons':lst_to_add_from
                }
            },
            'query':{
                'match_all':{}
            }
        }

        self.es.update_by_query(index=self.index,body=query,refresh=True)
