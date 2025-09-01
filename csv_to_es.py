import pandas as pd
from elasticsearch import Elasticsearch

class CsvToEs:
    def __init__(self,csv_path,index):
        self.es = Elasticsearch('http://localhost:9200')
        self.df = pd.read_csv(csv_path)
        self.index = index

    def create_map(self,dict_field_type):
        map_dict = {}
        for key,val in dict_field_type.items():
            map_dict[key] = {'type': val}
        mapping = {'properties':map_dict}
        self.es.indices.create(index=self.index,mappings=mapping)

    def input_data(self):
        for id,row in self.df.iterrows():
            self.es.index(index=self.index,body=row.to_dict())


# a = Elasticsearch('http://localhost:9200')
# a.indices.delete(index='tweets')