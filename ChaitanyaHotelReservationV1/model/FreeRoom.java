package model;

public class FreeRoom extends Room {

    public FreeRoom(String num, RoomType type){
        super(num,0.0,type);
    }

    public String toString(){
        return "FREE Room "+getRoomNumber()+" | "+getRoomType();
    }
}