import requests
import hashlib
import sys
def request_api_data(query_data):
    url = 'https://api.pwnedpasswords.com/range/' + query_data
    res = requests.get(url)
    if res.status_code !=200:
        raise RuntimeError(f"Error Fetching: {res.status_code}, check the api and try againagain")
    return res
def get_password_leaks_count(hashes, hash_to_check):
    hashes = (line.split(':') for line in hashes.text.splitlines())
    for h, count in hashes:
        if  h == hash_to_check:
            return  count
    return 0

def pwned_api_check(password):
    sha1pass = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    first_5_char, tail = sha1pass[:5], sha1pass[5:]
    response = request_api_data(first_5_char)
    return get_password_leaks_count(response, tail)

def main(args):
    for password in args:
        count = pwned_api_check(password)
        if count:
            print(f"{password} was found {count} times")
        else:
            print(f'{password} was NOt found keep going')
        return  'done!'

if __name__=='__main__':
    sys.exit(main(sys.argv[1:]))