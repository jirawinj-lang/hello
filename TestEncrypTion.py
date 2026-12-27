


# Encrypt password ot be safer
import base64
def encrypt(password):
    encode_byte = base64.b64encode(password.encode())
    print(f'Encode you password to be safer>>> {encode_byte}')



user_password = input('Taking you password to encdoe: ')
encrypt(user_password)