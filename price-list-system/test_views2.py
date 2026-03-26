import os
import sys
sys.path.append(os.path.join(os.getcwd(), 'price-list-system'))
from app.sellercloud import get_token, BASE_URL
import requests
print('BASE:', BASE_URL)
token = get_token()
url = f'{BASE_URL}/rest/api/Catalog/Views'
print(requests.get(url, headers={'Authorization': f'Bearer {token}'}).text[:500])
