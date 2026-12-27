import requests

def classify_status(code):
    if code >= 200 and code <= 299:
        return 'Success'
    elif code >= 300 and code <= 399:
        return 'Redirect'
    elif code >= 400 and code <= 499:
        return 'Client error'
    elif code >= 500 and code <= 599:
        return 'Server error'
    else:
        return 'Unknown'

urls = ["https://munyai-khuthadzo.github.io",
        "https://munyai-khuthadzo.github.io/no-such-page",
        "http://munyai-khuthadzo.github.io"
        ]



for url in urls:
    response = requests.get(url)
    print("\nRequests Results:")
    print(f"URL: {url}, Status_code:{response.status_code}, Result: {classify_status(response.status_code)}")
    
    for hop in response.history:
        print(f"Redirect:{hop.status_code}, Result: {classify_status(hop.status_code)}")