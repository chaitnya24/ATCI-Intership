package api;

import model.*;
import service.*;

import java.util.*;

public class HotelResource {

    private final CustomerService cs = CustomerService.getInstance();
    private final ReservationService rs = ReservationService.getInstance();

    /* ---------- CUSTOMER ---------- */

    public void createCustomer(String first,
                               String last,
                               String email){

        cs.addCustomer(new Customer(first,last,email));
    }

    public Customer getCustomer(String email){
        return cs.getCustomer(email);
    }

    /* ---------- ROOMS ---------- */

    public IRoom getRoom(String roomNumber){

        for(IRoom r : rs.getAllRooms()){
            if(r.getRoomNumber().equals(roomNumber)){
                return r;
            }
        }
        return null;
    }

    public Collection<IRoom> findRooms(Date in, Date out){
        return rs.findAvailableRooms(in,out);
    }

    public Collection<IRoom> findRecommendedRooms(Date in, Date out){
        return rs.findRecommendedRooms(in,out);
    }

    /* ---------- RESERVATIONS ---------- */

    public Reservation bookRoom(String email,
                                IRoom room,
                                Date in,
                                Date out){

        Customer c = cs.getCustomer(email);

        if(c == null){
            throw new IllegalArgumentException(
                    "Customer not registered");
        }

        return rs.reserveRoom(c,room,in,out);
    }

    // 🔥 THIS FIXES YOUR ERROR
    public Collection<Reservation> getReservations(String email){

        Customer c = cs.getCustomer(email);

        if(c == null){
            throw new IllegalArgumentException(
                    "Customer not found");
        }

        return rs.getCustomerReservations(c);
    }
}
