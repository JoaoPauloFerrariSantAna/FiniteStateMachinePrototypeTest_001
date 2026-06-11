from state import State
from player import Player
from action import Action

def main() -> int:
    p = Player("john")

    while(True):
        for action in Action:
            p.setAction(action)
            p.setState()
        
        if(p.getState() == State.WALKING):
            while(p.getState() == State.WALKING):
                print("WALKING")
        
        if(p.getState() == State.JUMPING):
            while(p.getState() == State.JUMPING):
                print("JUMPING")

        if(p.getAction() == State.RUNNING):
            while(p.getState() == State.RUNNING):
                print("RUNNING")

        

    return 0

if(__name__ == "__main__"):
    main()