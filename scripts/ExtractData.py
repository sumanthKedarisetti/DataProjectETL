
import requests
import logging
from requests.exceptions import HTTPError,Timeout,ConnectionError,RequestException
import urllib3
urllib3.disable_warnings()

#configure Logging

logging.basicConfig(level=logging.INFO)
def FetchStocksData():

    
    url="https://api.massive.com/v3/reference/tickers"
    logging.info(f"Got the url:{url}")

    parameters={
        "market":"stocks",
        "active":True,
        "order":"asc",
        "limit":2,
        "sort":"ticker",
        "apiKey":"3pdz9MlETTqu5opQJH1OK4T4eT8pj9Tc"

    }
    logging.info("Got all the parameters")
    try:
        logging.info("Trying to call the API")
        response=requests.get(url,params=parameters,timeout=10)
        response.raise_for_status()

        try:
            data=response.json()
            logging.info("Got the response")
            results=data.get("results")
            for result in results:
                name=result.get("name")
                print(f"The Name is:{name}")
                locale=result.get("locale")
                print(f"The locale is :{locale}")
            

        except ValueError as valerr:
            logging.error(f"The response is not good and err is {valerr}")

    except HTTPError as Httperr:
        logging.error(f"failed due to :{Httperr}")
    except Timeout as timeout:
        logging.error(f"failed due to {timeout}")
    except ConnectionError as connectionissue:
        logging.error(f"failed due to {connectionissue}")
    except RequestException as reqexc:
        logging.error(f"failed due to {reqexc}")
FetchStocksData()