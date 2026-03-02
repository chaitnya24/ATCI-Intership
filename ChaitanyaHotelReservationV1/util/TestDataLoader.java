package util;

import model.*;
import service.*;

import java.util.*;

public class TestDataLoader {

    public static void load(){

        ReservationService rs = ReservationService.getInstance();
        CustomerService cs = CustomerService.getInstance();

        // ---- CUSTOMERS ----
        Customer c1 = new Customer("John","Doe","john@gmail.com");
        Customer c2 = new Customer("Alice","Smith","alice@yahoo.com");

        cs.addCustomer(c1);
        cs.addCustomer(c2);

        // ---- ROOMS ----
        rs.addRoom(new Room("101", 1500.0, RoomType.SINGLE));
        rs.addRoom(new Room("102", 2000.0, RoomType.DOUBLE));
        rs.addRoom(new FreeRoom("103", RoomType.SINGLE));
        rs.addRoom(new FreeRoom("104", RoomType.DOUBLE));

        // ---- RESERVATIONS ----
        Calendar cal = Calendar.getInstance();

        cal.add(Calendar.DATE, 1);
        Date in = cal.getTime();

        cal.add(Calendar.DATE, 3);
        Date out = cal.getTime();

        rs.reserveRoom(c1, rs.getAllRooms().iterator().next(), in, out);

        System.out.println("Dummy data loaded successfully!");
    }
}
