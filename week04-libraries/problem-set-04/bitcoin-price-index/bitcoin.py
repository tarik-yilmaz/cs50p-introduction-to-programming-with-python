import requests
import sys

API_KEY = "bbf6677982b33c92fb0b161afbbe7f08f20db5e93d73457392790a7b296a0043"

def main():

    # If there is no command line argument, exit with error
    if len(sys.argv) != 2:
        print("Error: too few arguments!")
        sys.exit(1)

    # Try converting input from command line to float, exit with error
    try:
        bitcoin_amount = float(sys.argv[1])
    except ValueError:
        print("Error: Cannot convert input to a number!")
        sysexit(1)


    # Add Api-Endpoint with the api-key as parameter as a f string
    url = f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={API_KEY}"


    try:
        # Send a HTTP GET requests to CoinCap-API
        response = requests.get(url)
        # Show status code if there is any error
        response.raise_for_status()

        # Save the response in json-format to a variable
        data = response.json()

        # Fetch the price from the dictionary data = priceUsd and convert it to a float
        price_in_usd =  float(data["data"]["priceUsd"])

    # Catch Request and Network errors
    except requests.RequestException:
        print("Error: Cannot reach network!")
        sys.exit(1)


    # Calculate the total amount
    total = bitcoin_amount * price_in_usd

    # Format to four decimal places with a thousands separator
    print(f"${total:,.4f}")


# Call main()
if __name__ == "__main__":
    main()
