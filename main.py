n = 'Max'
l = 1234


# construct
class Hero:
    def __init__(self, name, lvl,hp,gold):
        self.name = name
        self.lvl = lvl
        self.hp = hp
        self.gold = gold


    def die(self):
        print(f"{self.name} умирает и теряет {self.gold / 10} золота")

legion = Hero("Legion", 15,500, 2500 )
print(legion.name)
print(legion.lvl)
print(legion.hp)

primalbeast = Hero("Primal beast",30,2000,10000)
print(primalbeast.name)
print(primalbeast.lvl)
print(primalbeast.hp)
legion.die()


#git config --global user.name "maksatmkkk"
#git config --global user.email "kraftmaks2008@gmail.com"
# git init
# git remote add origin https://github.com/maksatmkkk/oop.git