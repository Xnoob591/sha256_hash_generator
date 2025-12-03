import hashlib
import sys

def generate_sha256(input_string):
    """Generates SHA256 hash of the given input string."""
    hash_object = hashlib.sha256()
    hash_object.update(input_string.encode('utf-8'))
    hashed = hash_object.hexdigest()
    print(hashed, "encoded")
    
    return hashed # returning hexadecimal representation of hash
if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: python3 sha_256_generator.py <input_string>")
        sys.exit(1)
    input_string = sys.argv[1]  # getting input string from command line argument
    hashed = generate_sha256(input_string)  # calling generate_sha256 function
    print(f"SHA256 hash of input '{input_string}' is: {hashed}")

