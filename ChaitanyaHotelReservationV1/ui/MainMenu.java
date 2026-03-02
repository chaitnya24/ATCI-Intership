package ui;

import api.*;
import model.*;

import java.util.*;

public class MainMenu {

    private static final HotelResource hr =
            new HotelResource();
    private static final Scanner sc =
            new Scanner(System.in);

    public static void start(){

        boolean run = true;

        while(run){

            System.out.println(
              "\n1.Find Room\n2.My Reservations\n3.Create Account\n4.Admin\n5.Exit");

            int ch = Integer.parseInt(sc.nextLine());

            switch(ch){

                case 1:
                    findAndBookRoom();
                    break;

                case 2:
                    System.out.print("Email: ");
                    hr.getReservations(sc.nextLine())
                      .forEach(System.out::println);
                    break;

                case 3:
                    System.out.print("First: ");
                    String f = sc.nextLine();
                    System.out.print("Last: ");
                    String l = sc.nextLine();
                    System.out.print("Email: ");
                    String e = sc.nextLine();
                    hr.createCustomer(f,l,e);
                    break;

                case 4:
                    AdminMenu.start();
                    break;

                case 5:
                    run=false;
                    break;
            }
        }
    }

    /* -------- FIND ROOM FLOW -------- */

    private static void findAndBookRoom(){

        try{
            System.out.print("Check-in (yyyy-mm-dd): ");
            Date in = java.sql.Date.valueOf(sc.nextLine());

            System.out.print("Check-out (yyyy-mm-dd): ");
            Date out = java.sql.Date.valueOf(sc.nextLine());

            Collection<IRoom> rooms =
                    hr.findRooms(in,out);

            // No rooms → recommend
            if(rooms.isEmpty()){

                System.out.println(
                        "No rooms available. Trying recommended dates...");

                Collection<IRoom> rec =
                        hr.findRecommendedRooms(in,out);

                if(rec.isEmpty()){
                    System.out.println(
                      "No rooms available even after 7 days.");
                    return;
                }

                System.out.println(
                  "Rooms available after 7 days:");

                rec.forEach(System.out::println);

                System.out.print(
                  "Book with new dates? (yes/no): ");

                if(!sc.nextLine()
                        .equalsIgnoreCase("yes"))
                    return;

                Calendar c = Calendar.getInstance();
                c.setTime(in);
                c.add(Calendar.DATE,7);
                in = c.getTime();

                c.setTime(out);
                c.add(Calendar.DATE,7);
                out = c.getTime();
            }
            else{
                rooms.forEach(System.out::println);
            }

            System.out.print("Room number: ");
            String num = sc.nextLine();

            IRoom room = hr.getRoom(num);
            if(room==null){
                System.out.println("Invalid room!");
                return;
            }

            System.out.print("Email: ");
            String email = sc.nextLine();

            hr.bookRoom(email, room, in, out);
            System.out.println("✅ Room booked!");

        }catch(Exception e){
            System.out.println("Error: "+e.getMessage());
        }
    }
}
