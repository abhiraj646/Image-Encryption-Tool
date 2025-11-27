from PIL import Image
import numpy as np

def encrypt_image(input_path, output_path, key):
    img = Image.open(input_path)
    img_arr = np.array(img)

    encrypted_arr = (img_arr + key) % 256

    encrypted_img = Image.fromarray(encrypted_arr.astype('uint8'))
    encrypted_img.save(output_path)

    print("Image encrypted successfully! Saved as:", output_path)


def decrypt_image(input_path, output_path, key):
    img = Image.open(input_path)
    img_arr = np.array(img)

    decrypted_arr = (img_arr - key) % 256

    decrypted_img = Image.fromarray(decrypted_arr.astype('uint8'))
    decrypted_img.save(output_path)

    print("Image decrypted successfully! Saved as:", output_path)


print("=== IMAGE ENCRYPTION TOOL ===")
print("1. Encrypt Image")
print("2. Decrypt Image")

choice = input("Choose an option (1/2): ")

if choice not in ["1", "2"]:
    print("Invalid choice! Please select 1 or 2.")
    exit()

input_path = input("Enter input image path: ")
output_path = input("Enter output image path: ")
key = int(input("Enter encryption key (0-255): "))

if choice == "1":
    encrypt_image(input_path, output_path, key)

elif choice == "2":
    decrypt_image(input_path, output_path, key)
