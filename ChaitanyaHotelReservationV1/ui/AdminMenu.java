package ui;

import api.*;
import model.*;

import java.util.*;

public class AdminMenu {

    private static final AdminResource ar =
            new AdminResource();
    private static final Scanner sc =
            new Scanner(System.in);

    public static void start(){

        boolean run = true;

        while(run){

            System.out.println(
             "\n1.Add Room\n2.See All Customers\n3.See All Rooms\n4.See All Reservations\n5.Back");

            int ch = Integer.parseInt(sc.nextLine());

            switch(ch){

                case 1:
                    addRoom();
                    break;

                case 2:
                    ar.getAllCustomers()
                      .forEach(System.out::println);
                    break;

                case 3:
                    ar.getAllRooms()
                      .forEach(System.out::println);
                    break;

                case 4:
                    ar.getAllReservations()
                      .forEach(System.out::println);
                    break;

                case 5:
                    run=false;
                    break;
            }
        }
    }

    private static void addRoom(){

        System.out.print("Room number: ");
        String n = sc.nextLine();

        System.out.print("1.SINGLE 2.DOUBLE: ");
        int t = Integer.parseInt(sc.nextLine());

        RoomType type;

        if(t==1){
            type = RoomType.SINGLE;
        }
        else if(t==2){
            type = RoomType.DOUBLE;
        }
        else{
            System.out.println(
              "Invalid! Enter 1 or 2 only");
            return;
        }

        System.out.print("Price: ");
        double p =
                Double.parseDouble(sc.nextLine());

        if(p==0)
            ar.addRoom(new FreeRoom(n,type));
        else
            ar.addRoom(new Room(n,p,type));
    }
}
