class SwitchController:

    def __init__(self):

        self.current = "Raft"

    def switch(self, new):

        if new != self.current:

            print(
                f"\nSwitching "
                f"{self.current} -> {new}"
            )

            self.current = new