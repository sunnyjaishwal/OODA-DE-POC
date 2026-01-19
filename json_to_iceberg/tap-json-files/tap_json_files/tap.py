import json
from singer_sdk import Tap, Stream
from singer_sdk import typing as th

class JsonFileStream(Stream):
    name = "json_data"
    primary_keys = []
    schema = th.PropertiesList(
        th.Property("hotel_id", th.StringType),
        th.Property("date", th.StringType),
        th.Property("price", th.IntegerType),
        th.Property("currency", th.StringType),
        th.Property("source", th.StringType),
    ).to_dict()

    def get_records(self, context):
        path = self.config["path"]
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            for row in data:
                yield row


class TapJsonFiles(Tap):
    name = "tap-json-files"
    config_jsonschema = th.PropertiesList(
        th.Property("path", th.StringType, required=True),
    ).to_dict()

    def discover_streams(self):
        return [JsonFileStream(self)]
