package service;

import model.*;
import java.util.*;

public class ReservationService {

    private static ReservationService instance;

    private final Map<String, IRoom> rooms = new HashMap<>();
    private final List<Reservation> reservations = new ArrayList<>();

    private ReservationService(){}

    public static ReservationService getInstance(){
        if(instance == null){
            instance = new ReservationService();
        }
        return instance;
    }

    /* ---------- ROOMS ---------- */

    public boolean addRoom(IRoom room){
        return addRoomInternal(room); // private method
    }

    public Collection<IRoom> getAllRooms(){
        return rooms.values();
    }

    /* ---------- SEARCH ---------- */

    public Collection<IRoom> findAvailableRooms(Date in, Date out){

        validateDates(in, out);

        List<IRoom> available = new ArrayList<>(rooms.values());

        for(Reservation r : reservations){
            if(isOverlapping(r, in, out)){
                available.remove(r.getRoom());
            }
        }
        return available;
    }

    // 🔥 Recommended rooms (+7 days)
    public Collection<IRoom> findRecommendedRooms(Date in, Date out){

        Calendar cal = Calendar.getInstance();

        cal.setTime(in);
        cal.add(Calendar.DATE, 7);
        Date newIn = cal.getTime();

        cal.setTime(out);
        cal.add(Calendar.DATE, 7);
        Date newOut = cal.getTime();

        return findAvailableRooms(newIn, newOut);
    }

    /* ---------- RESERVATION ---------- */

    public Reservation reserveRoom(Customer c, IRoom room,
                                   Date in, Date out){

        validateDates(in, out);

        for(Reservation r : reservations){
            if(isOverlapping(r, in, out) &&
               r.getRoom().equals(room)){
                throw new IllegalArgumentException(
                        "Room already booked");
            }
        }

        Reservation res =
                new Reservation(c, room, in, out);

        reservations.add(res);
        return res;
    }

    public Collection<Reservation> getCustomerReservations(Customer c){

        List<Reservation> list = new ArrayList<>();

        for(Reservation r : reservations){
            if(r.getCustomer().equals(c)){
                list.add(r);
            }
        }
        return list;
    }

    public Collection<Reservation> getAllReservations(){
        return reservations;
    }

    /* ---------- PRIVATE METHODS ---------- */

    private boolean addRoomInternal(IRoom room){
        if(rooms.containsKey(room.getRoomNumber())){
            return false;
        }
        rooms.put(room.getRoomNumber(), room);
        return true;
    }

    private boolean isOverlapping(Reservation r,
                                  Date in, Date out){

        return r.getCheckInDate().before(out) &&
               r.getCheckOutDate().after(in);
    }

    // 🔥 Date validation
    private void validateDates(Date in, Date out){

        Date today = new Date();

        if(in.before(today)){
            throw new IllegalArgumentException(
                    "Check-in date cannot be in past");
        }

        if(!out.after(in)){
            throw new IllegalArgumentException(
                    "Checkout must be after check-in");
        }

        long diff = out.getTime() - in.getTime();
        long hours = diff / (1000 * 60 * 60);

        if(hours < 24){
            throw new IllegalArgumentException(
                    "Minimum stay is 24 hours");
        }
    }
}
