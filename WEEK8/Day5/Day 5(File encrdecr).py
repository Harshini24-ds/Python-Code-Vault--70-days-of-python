#File Encryption and Decryption Fernet
from cryptography.fernet import Fernet
key=Fernet.generate_key()
with open('secret.key','wb') as key_file: #openeing file to store binary number
    key_file.write(key)
    print("Key Generated and saved to secret.key file")

#Encryption
from cryptography.fernet import Fernet

# Load key
with open("secret.key", "rb") as key_file:
    key = key_file.read()

cipher = Fernet(key)

input_file = r"C:\Users\harsh\Desktop\Python\WEEK8\message.txt"
output_file = r"C:\Users\harsh\Desktop\Python\WEEK8\message.txt.enc"

# Read the file
with open(input_file, "rb") as f:
    data = f.read()

# Encrypt
encrypted = cipher.encrypt(data)

# Save encrypted file
with open(output_file, "wb") as f:
    f.write(encrypted)

print("Encryption completed")

#Decryption
from cryptography.fernet import Fernet
with open('secret.key','rb') as key_file:
    key=key_file.read()
    cipher_suite=Fernet(key)
    encrypted_file = r"C:\Users\harsh\Desktop\Python\WEEK8\message.txt.enc"
    output_decrypted = r"C:\Users\harsh\Desktop\Python\WEEK8\final.txt"
    with open(encrypted_file,'rb') as enc_file:
        da=enc_file.read()
        decrypted_data=cipher_suite.decrypt(da)
        with open(output_decrypted,'wb') as fil:
            fil.write(decrypted_data)
print("Decryption completed")