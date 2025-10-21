import geocoder

g = geocoder.ip('me')   # detects current user IP
print(g.latlng)         # [latitude, longitude]
print(g.city, g.country)