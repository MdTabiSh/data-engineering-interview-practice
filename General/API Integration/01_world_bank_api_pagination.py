import requests
def getWorldBankOpenData(country_code, indicator, page_size= 10 ):
    all_observations = []
    try:
        url = f"https://api.worldbank.org/v2/country/{country_code}/indicator/{indicator}"
        page_no=1
        params= {
            "format": "JSON",
            "per_page": page_size,
            "page": page_no
        }
        response = requests.get(url=url, params=params, timeout=30)
        response.raise_for_status()
        metadata, observations = response.json()
        initial_metadata= metadata
        total_pages = metadata.get("pages")
        total_records = metadata.get("total")
        print(f"Started Working on Page No {page_no} out of total pages {total_pages} and Total Records {total_records}")
        if observations:
            all_observations.extend(observations)
        page_no+=1
        latest_metadata = metadata

        while(total_pages>= page_no):            
            params= {
                    "format": "JSON",
                    "per_page": page_size,
                    "page": page_no
                }
            print(f"Started Working on Page No {page_no} out of total pages {total_pages} and Total Records {total_records}")
            response = requests.get(url=url, params=params, timeout=30)
            response.raise_for_status()
            metadata, observations = response.json()
            new_total_records = metadata.get("total")
            new_total_pages = metadata.get("pages")
            if new_total_records!=total_records or new_total_pages != total_pages:
                print(f"New Records found. Updating Total pages to {total_pages} and new records to {total_records}")   
                total_records = new_total_records
                total_pages = new_total_pages
                print(
                        f"Updated metadata:\nTotal pages = {total_pages},\n\
                        Total records = {total_records}"
                    )
            latest_metadata = metadata
            
            if observations:
                all_observations.extend(observations)
            page_no+=1

        return {
            "status_code": 200,
            "success": True,
            "message": "All Records Fetched Successfully",
            "data":{
                "observations": all_observations,
                "metadata":{
                "initial_metadata": initial_metadata,
                "latest_metadata": latest_metadata
                }
            }

        }
    
    except requests.exceptions.RequestException as e:
        print(str(e))
        return {
            "status_code": 500,
            "success": False,
            "message": str(e),
            "data": None
        }

if __name__=="__main__":
    per_page = 10
    country= "IND"
    indicator = "NY.GDP.MKTP.CD"
    response = getWorldBankOpenData(country_code= country, indicator=indicator, page_size=per_page)
    if response["success"]:
        observations = response["data"]["observations"]
        metadata = response["data"]["metadata"]

        print("Expected records:", metadata["latest_metadata"]["total"])
        print("Fetched records:", len(observations))
        print("First observation:", observations[0])
        print("Last observation:", observations[-1])