from state import State
from action import Action

class Player:
    def __init__(self, name: str) -> None:
        self.__name = name
        self.__level = 1
        self.__state = State.WALKING
        self.__action = Action.WALK

    def getName(self) -> str:
        return self.__name
    
    def getState(self) -> State:
        return self.__state
    
    def getAction(self) -> Action:
        return self.__action
    
    def setState(self) -> None:
        if(self.__action == Action.WALK):
            self.__state = State.WALKING
        
        if(self.__action == Action.JUMP):
            self.__state = State.JUMPING
        
        if(self.__action == Action.RUN): self.__state = State.RUNNING

    def setAction(self, action: Action) -> None:
        print(f"Do you wish to [{action.name}] (y/n)?")
        print(">>> ", end='')

        acceptChangeState: str = input()
        
        if(acceptChangeState == 'y'):
            self.__action = action