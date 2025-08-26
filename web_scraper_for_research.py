import requests
import re
from bs4 import BeautifulSoup
from word2number import w2n

def scrape_numbers(url):
    try:
        # fetch content of site
        response = requests.get(url, timeout=10)
        # raise an exception for bad status codes
        response.raise_for_status() 

        # parse htlm content
        soup = BeautifulSoup(response.text, 'html.parser')
        text_content = soup.get_text()

        # reg expression to find digit-based numbers, including commas and decimals
        # Matches: "1,234.56", "123", "-500"
        digit_number_pattern = r'-?\d{1,3}(?:,?\d{3})*(?:\.\d+)?'
        digit_numbers = re.findall(digit_number_pattern, text_content)

        # clean and convert digit-based numbers to floats
        processed_digits = [
            float(num.replace(',', '')) for num in digit_numbers
            if num.replace(',', '').replace('.', '', 1).isdigit()
        ]

        # extract potential number words
        word_numbers = []
        # get all words then check if they can be converted to a number
        # note to self it wont work for numbers like forty two without the - sign
        for word in text_content.split():
            try:
                num = w2n.word_to_num(word)
                word_numbers.append(float(num))
            except ValueError:
                continue
        # combine and deduplicate lists so converting everything to a float
        all_numbers = processed_digits + word_numbers
        return list(set(all_numbers))

    except requests.exceptions.RequestException as e:
        print(f"Error fetching the URL: {e}")
        return None
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

if __name__ == "__main__":
    # put site link in 'https://www.state.gov/reports/2024-trafficking-in-persons-report/united-states/'
    # target_url = ''
    
    scraped_numbers = scrape_numbers(target_url)

    if scraped_numbers:
        print(f"numbers found on the page: {scraped_numbers}")
        
        # convert the strings to numeric types if needed
        try:
            numeric_list = [float(num) for num in scraped_numbers]
            print(f"nums as floats: {numeric_list}")
        except ValueError as e:
            print(f"unable to convert all extracted strings to floats: {e}")

