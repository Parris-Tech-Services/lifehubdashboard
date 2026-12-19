import unittest
from fun_text_game_base import Game

class GuideTest(unittest.TestCase):
    def setUp(self):
        self.game=Game()
        self.out=[]
        self.game.say=self.out.append

    def run_cmd(self,line):
        self.out.clear()
        self.assertTrue(self.game.dispatch(line))
        return " ".join(self.out)

    def test_hint(self):
        self.assertIn("rusty key",self.run_cmd("hint"))
        self.run_cmd("take rusty key")
        self.run_cmd("east")
        self.assertIn("Walk east",self.run_cmd("hint"))
        self.game._p6["quests"]["heal_grove"]["state"]="accepted"
        self.assertIn("herb",self.run_cmd("hint"))

    def test_examine(self):
        for name,word in (("room","Sanctum"),("caretaker","pillars"),("key","East Gate"),("apple","cannot")):
            self.assertIn(word,self.run_cmd("examine "+name))

    def test_log(self):
        self.assertIn("herb 0/2",self.run_cmd("questlog"))
        self.game._p6["quests"]["heal_grove"]["state"]="turned_in"
        self.assertIn("Reward collected",self.run_cmd("questlog"))

    def test_travel(self):
        self.run_cmd("travel post")
        self.assertEqual(self.game.cur_room,"sanctum")
        self.game.cur_room="wilds_camp"
        self.run_cmd("east")
        self.assertEqual(self.game.cur_room,"wilds_post")
        self.run_cmd("west")
        for dest,room in (("sanctum","sanctum"),("post","wilds_post"),("camp","wilds_camp")):
            self.run_cmd("travel "+dest)
            self.assertEqual(self.game.cur_room,room)

    def test_recipes(self):
        self.game._p3["mats"]["fiber"]=2
        self.assertIn("1 fiber (2 held)",self.run_cmd("recipes"))
        self.assertIn("1 fish",self.run_cmd("recipes"))
        self.assertEqual(self.game._p3["mats"]["fiber"],2)
