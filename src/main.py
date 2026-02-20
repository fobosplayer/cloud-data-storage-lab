from api import *
from model import JobData
import pickle
from datetime import datetime


def main():
    parsers_list: list[BaseApi] = [
        # ArbeitnowApi(),
    ]
    
    for parser in parsers_list:
        parser_class_name = parser.__class__.__name__
        current_date = datetime.now()
        parser_data: list[JobData] = parser.get(1, 100)
        data_save_file = open(f"./data/{parser_class_name}-{current_date:%Y-%m-%d %H-%M-%S}.pkl", "wb")
        pickle.dump(parser_data, data_save_file)


if __name__ == "__main__":
    main()
