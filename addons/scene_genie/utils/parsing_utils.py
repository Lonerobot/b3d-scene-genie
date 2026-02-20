import json

class ParsingUtils:
    @staticmethod
    def loadJSONfromFile(file):
        with open(file, 'r') as myfile:
            data=myfile.read()
        return json.loads(data)

