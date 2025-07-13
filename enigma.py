import json
import sys


class Enigma:
    def __init__(self, hash_map, wheels, reflector_map):
        self.hash_map = hash_map
        self.wheels = wheels
        self.reflector_map = reflector_map


    def get_key_by_value(self, num):
        for key, value in self.hash_map.items():
            if value == num:
                return key
        return None

    def encrypt_char(self, c, alpha_count):
        if (not c.isalpha()) or (not c.islower()):
            self.update_wheels(alpha_count)
            return c, alpha_count
        NUMOFLETTERS, A, B ,C = 26, 0, 1, 2
        i = self.hash_map[c]
        hash_val = (2*self.wheels[A] - self.wheels[B] + self.wheels[C])
        if hash_val != 0:
            i+=hash_val
        else:
            i+=1
        i %= NUMOFLETTERS
        c1 = self.get_key_by_value(i)
        c2 = self.reflector_map[c1]
        i = self.hash_map[c2]
        if hash_val != 0:
            i -= hash_val
        else:
            i -= 1
        alpha_count += 1
        self.update_wheels(alpha_count)
        return self.get_key_by_value(i % 26), alpha_count

    def update_wheels(self, iteration_number):
        A, B, C = 0, 1, 2
        self.wheels[A] +=1
        if self.wheels[A] > 8:
            self.wheels[A] = 1
        if iteration_number % 2 == 0:
            self.wheels[B] *= 2
        else:
            self.wheels[B] -= 1
        if(iteration_number % 10 == 0):
            self.wheels[C] = 10
        elif iteration_number % 3 == 0:
            self.wheels[C] = 5
        else:
            self.wheels[C] = 0

    def encrypt(self, message):
        base_wheels = list(self.wheels)
        encrypt_message = []
        iteration_num = 0
        for letter in message:
            encrypt, iteration_num = self.encrypt_char(letter, iteration_num)
            encrypt_message.append(encrypt)
        self.wheels = base_wheels
        return ''.join(encrypt_message)



class JSONFileException(ValueError):
        pass

def load_enigma_from_path(path):
    try:
        with open(path, 'r') as file:
            dict = json.load(file)

        my_hash_map = dict["hash_map"]
        my_wheels = dict["wheels"]
        my_reflector_map = dict["reflector_map"]
    except (KeyError, IOError, ValueError):
        raise JSONFileException()

    return Enigma(my_hash_map, my_wheels, my_reflector_map)

if __name__ == "__main__":
    config_path, input_path, output_path = "", "", ""
    for i in range(1, len(sys.argv), 2):
        if sys.argv[i] == "-c":
            config_path = sys.argv[i + 1]
        elif sys.argv[i] == "-i":
            input_path = sys.argv[i + 1]
        elif sys.argv[i] == "-o":
            output_path = sys.argv[i + 1]
        else:
            print(f"Usage: python3 enigma.py -c "f"{config_path} -i "
                  f"{input_path} -o {output_path}",file = sys.stderr)
            exit(1)
    if config_path == "" or input_path == "":
        print(f"Usage: python3 enigma.py -c "f"{config_path}"
              f" -i {input_path} -o {output_path}",file= sys.stderr)
        exit(1)
    try:
        enigma = load_enigma_from_path(config_path)
    except JSONFileException:
        print("The enigma script has encountered an error", file = sys.stderr)
        exit(1)

    try:
        input_file = open(input_path, "r")
    except Exception:
        print("The enigma script has encountered an error", file=sys.stderr)
        exit(1)

    if output_path != "":
        try:
            output_file = open(output_path, "w")
        except Exception:
            print("The enigma script has encountered an "
                  "error", file = sys.stderr)
            exit(1)
    else:
        output_file = sys.stdout
    for line in input_file:
        print(enigma.encrypt(line), file = output_file, end = "")
    input_file.close()
    output_file.close()