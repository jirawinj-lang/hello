# for encrypt a password to be safer
import base64
def encryppass(password):
    encode_byte = base64.b64encode(password.encode())
    print(f'encode your password to {encode_byte}')


user_input = input('Taking your password: ')
encryppass(user_input)


import base64
def decryptpass(secret_string):
    decode_byte = base64.b64decode(secret_string)
    decode_data = decode_byte.decode()
    print(f'decode your password to {decode_data}')


encode = input("take your encode string: ")
decryptpass(encode)