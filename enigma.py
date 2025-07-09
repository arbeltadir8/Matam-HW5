
class Enigma:
    def __init__(self, hash_map, wheels, reflector_map):
        self.hash_map = hash_map
        self.wheels = wheels
        self.reflector_map = reflector_map

    def encrypt(self, message):
        pass

    def encrypt_char(self, c, iteration_number):
        if (not c.isalpha()) or (not c.islower()):
            self.update_wheels(iteration_number)
            return c, iteration_number
        NUMOFLETTERS, A, B ,C = 26, 0, 1, 2
        i = self.hash_map[c]
        hash_val = (2*self.wheels[A] - self.wheels[B] + self.wheels[C])
        if hash_val != 0:
            i+=hash_val
        else:
            i+=1
        i %= NUMOFLETTERS
        c1 = self.hash_map[i]
        c2 = self.reflector_map[c1]
        i = self.hash_map[c2]
        if hash_val != 0:
            i -= hash_val
        else:
            i -= 1
        iteration_number += 1
        self.update_wheels(iteration_number)
        return self.hash_map[i % NUMOFLETTERS], iteration_number

    def update_wheels(self, iteration_number):
        A, B, C = 0, 1, 2
        self.wheels[A] +=1
        if self.wheels[A] == 8:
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



def load_enigma_from_path(path):
    pass
