import ui.MainMenu;
import util.TestDataLoader;

public class HotelApplication {

    public static void main(String[] args){

        TestDataLoader.load();   // 👈 loads dummy data
        MainMenu.start();
    }
}
