class stack:
    def __init__(self):
        self.stack = []

    def push(self,data):
       self.stack.append(data)
       print(f"Pushed Number : {data}")

    def pop(self):
        if self.stack != []:
            self.stack.pop()
        elif self.stack == []:
             print("Underflow")
             return

    def peek(self):
        print(f"Peek : {self.stack[-1]}")

    def is_empty(self):
        if len(self.stack) == 0:
            print("Empty Stack")
        else:
            print("Not A Empty Stack")

    def display(self):
        if self.stack != []:
            print(f"Final Stack : {self.stack}")

st = stack()
st.push(20)
st.push(30)
st.push(40)
st.push(50)
st.push(60)


st.pop()
st.peek()
st.is_empty()

st.display()
