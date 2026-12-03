
title = 'The Complete Technical SEO Audit Guide for Beginners: Checklist, Tools and Examples'

if len(title) > 60:
    print('\nTitle status:','Title too long')
else:
    print('\nTitle status:','Title length OK')


status = 404

if status == 200:
    print('OK')
elif status == 301:
    print('Moved permanently')
elif status == 404:
    print('Not found')
else:
    print('Other status')

statuses = [200,301,404,500]

for status in statuses:
    print('Status code:',status)

for code in statuses:
    if code >= 400:
        print('Error code:', code)


def is_error(code):
        if code >= 400:
            return True
        else:
            return False


print('\n',is_error(400))
print(is_error(404))
print(is_error(200))


def check_title(title):
    if len(title) > 60:
        return 'Title too long'
    else:
        return 'Title length OK'

print('\nTitle status:',check_title('Technical SEO Audit Guide'))
print('Title status(60 chars):',check_title('T'* 60))
print('Title status(61 chars):',check_title('T'* 61))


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


print('\nStatus:',classify_status(404))
print('Status:',classify_status(500))


test_codes = [199, 200, 299, 300, 399, 400, 499, 500, 599, 600
              ]



def classify_status(code):
    if  code >= 200  and code <= 299:
        return 'Success'
    elif code >= 300 and code <= 399:
        return 'Redirect'
    elif code >= 400 and code <= 499:
        return 'Client error'
    elif code >= 500 and code <= 599:
        return 'Server error'
    else:
        return 'Unknown'
for test_code in test_codes:
    print('Status:',test_code,classify_status(test_code))




