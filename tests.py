import requests
import unittest

BASE_URL= "http://localhost:5000"


class MyTest(unittest.TestCase):

    def test_requests(self):
 
## Post request test
        # TO-DO --> handle duplicate fields on api methods
        user = {
                "email": "jcfj@test.com",
                "name": "jcffj-sdd",
                "address": "jffcj"
                #"address": "Nothing."
        }
        headers = {'Content-type': 'application/json', 'Accept': 'text/plain'}
        response = requests.post(BASE_URL  + "/users", json=user, headers=headers)

        self.assertEqual(response.status_code, 200, "Unexpected status code")
        print(response.status_code, response.text)

## 500 server error , empty payload
        user = {
                # "email": "500@test.com",
                # "name5": "Kat_post",
                # "address": "This is the data we created.",

                }
        headers = {'Content-type': 'application/json', 'Accept': 'text/plain'}
        response = requests.post(BASE_URL + "/users", json=user, headers=headers)

        self.assertEqual(response.status_code, 500, "Unexpected status code")
        print(response.status_code, response.text)
        print(user)

## Not allowed 405 test
        invalid_idresponse = requests.patch(BASE_URL  + "/users/1")
        self.assertEqual(invalid_idresponse.status_code, 405, "Unexpected status code")
        print(invalid_idresponse.status_code, invalid_idresponse.text)

## Put request test
        update_user = {
        "email": "updatedm@test.com",
        "name": "Update",
        "address": "This is the updated user"
        }
        update_response=requests.put(BASE_URL + "/users/3", json=update_user, headers=headers)
        self.assertEqual(update_response.status_code, 200, "Unexpected status code")
        print(update_user)
        print(update_response.text)

## Delete valid user id
        delete_response=requests.delete(BASE_URL + "/users/2", )
        self.assertEqual(delete_response.status_code, 200, "Unexpected status code")
        print(delete_response.text, delete_response.status_code)

## Get deleted user test 404
        response=requests.get(BASE_URL + "/users/2")
        self.assertEqual(response.status_code, 404, "Incorrect status code")
        print(response.content,  response.status_code)

## Delete invalid user id = fail
# ToDO check if valid user id exists in db ?
#       delete_response=requests.delete(BASE_URL + "/users/97")
#      self.assertEqual(delete_response.status_code, 404, "Unexpected status code")
#     print(delete_response.text, delete_response.status_code)

## 415 Unsupported Media Type error test
        delete_invalid=requests.put(BASE_URL + "/users/1")
        self.assertEqual(delete_invalid.status_code, 415, "Unexpected status code")
        print(delete_invalid.text)

        response=requests.get(BASE_URL + "/users")
        self.assertEqual(response.status_code, 200, "Unexpected status code")
        print(response.text,response.status_code)

## Get all userstest
        get_response = requests.get(BASE_URL  + "/users")
        self.assertEqual(get_response.status_code, 200, "Unexpected status code")
       # print(get_response.json())


if __name__ == "__main__":
    unittest.main()

