from cryptography.fernet import Fernet 

key = Fernet.generate_key()
cipher = Fernet(key)

message = b"secret message to linux"
encrypted_message = cipher.encrypt(message)

decrypted_message = cipher.decrypt(encrypted_message)
print(decrypted_message.decode())