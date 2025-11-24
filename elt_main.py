from pipeline.extract import *
from pipeline.load import *
from pipeline.transform import *
from pipeline.utils.db_conn import *
from dotenv import load_dotenv
# Execute the functions when the script is run
if __name__ == '__main__':
    extract()
    load()
    transform()