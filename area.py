import streamlit as st

class Area:
    def __init__(self, name="", room_id="", length=0, breadth=0):
        self.name = name
        self.room_id = room_id
        self.length = length
        self.breadth = breadth

    def calculate_area(self):
        return self.length * self.breadth


def main():
    st.title("Room Area Calculator")

    # Input fields
    name = st.text_input("Enter name of room")
    room_id = st.text_input("Enter room ID")
    length = st.number_input("Enter length", min_value=0)
    breadth = st.number_input("Enter breadth", min_value=0)

    # Button
    if st.button("Calculate Area"):
        room1 = Area(name, room_id, length, breadth)

        st.subheader("Room Details")
        st.write("**Name:**", room1.name)
        st.write("**Room ID:**", room1.room_id)
        st.write("**Length:**", room1.length)
        st.write("**Breadth:**", room1.breadth)
        st.success(f"Area: {room1.calculate_area()}")


if __name__ == "__main__":
    main()
