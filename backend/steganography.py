import numpy as np
import os
from PIL import Image

# Delimiter to know where the text ends
DELIMITER = "#####"

def message_to_binary(message):
    if type(message) == str:
        return ''.join([format(ord(i), "08b") for i in message])
    elif type(message) == bytes or type(message) == np.ndarray:
        return [format(i, "08b") for i in message]
    elif type(message) == int or type(message) == np.uint8:
        return format(message, "08b")
    else:
        raise TypeError("Input type not supported")

def encode_text(image_path, secret_message, output_path):
    img = Image.open(image_path).convert("RGB")
    image = np.array(img)
    
    # Calculate the maximum bytes to encode
    n_bytes = image.shape[0] * image.shape[1] * 3 // 8
    
    # Check if the number of bytes to encode is less than the maximum bytes in the image
    if len(secret_message) + len(DELIMITER) > n_bytes:
        raise ValueError("Error encountered insufficient bytes, need bigger image or less data!!")
    
    secret_message += DELIMITER
    data_index = 0
    binary_secret_msg = message_to_binary(secret_message)
    data_len = len(binary_secret_msg)
    
    for values in image:
        for pixel in values:
            r, g, b = message_to_binary(pixel)
            
            # modify the least significant bit only if there is still data to store
            if data_index < data_len:
                pixel[0] = int(r[:-1] + binary_secret_msg[data_index], 2)
                data_index += 1
            if data_index < data_len:
                pixel[1] = int(g[:-1] + binary_secret_msg[data_index], 2)
                data_index += 1
            if data_index < data_len:
                pixel[2] = int(b[:-1] + binary_secret_msg[data_index], 2)
                data_index += 1
                
            if data_index >= data_len:
                break
    
    out_img = Image.fromarray(image)
    out_img.save(output_path, format="PNG")
    return True

def decode_text(image_path):
    img = Image.open(image_path).convert("RGB")
    image = np.array(img)
    binary_data = ""
    for values in image:
        for pixel in values:
            r, g, b = message_to_binary(pixel)
            binary_data += r[-1]
            binary_data += g[-1]
            binary_data += b[-1]
            
    # split by 8-bits
    all_bytes = [binary_data[i: i+8] for i in range(0, len(binary_data), 8)]
    
    # convert from bits to characters
    decoded_data = ""
    found_delimiter = False
    for byte in all_bytes:
        # Use try-except to avoid decoding errors on junk bytes
        try:
            val = int(byte, 2)
            # Avoid completely unprintable control characters to prevent memory blowout on huge random images
            if val > 127: 
                break
            decoded_char = chr(val)
            decoded_data += decoded_char
            if decoded_data[-5:] == DELIMITER:
                found_delimiter = True
                break
        except Exception:
            break
            
    if found_delimiter:
        return decoded_data[:-5]
    return ""

def encode_image(cover_path, secret_path, output_path):
    cover = Image.open(cover_path).convert("RGB")
    secret = Image.open(secret_path).convert("RGB")
    
    # resize secret image to cover image size
    secret = secret.resize(cover.size)
    
    cover_arr = np.array(cover)
    secret_arr = np.array(secret)
    
    # Zero out the 4 LSBs in the cover image
    cover_arr = cover_arr & 0xF0
    
    # Shift the 4 MSBs to the 4 LSBs in the secret image
    secret_arr = secret_arr >> 4
    
    # Combine the two images
    stego_arr = cover_arr | secret_arr
    
    stego_image = Image.fromarray(stego_arr)
    # Save as PNG to avoid compression loss
    stego_image.save(output_path, format="PNG")
    return True

def decode_image(stego_path, output_path):
    stego = Image.open(stego_path).convert("RGB")
    stego_arr = np.array(stego)
    
    # Extract the 4 LSBs and shift them to MSBs
    extracted_arr = (stego_arr & 0x0F) << 4
    
    extracted = Image.fromarray(extracted_arr)
    extracted.save(output_path, format="PNG")
    return True
