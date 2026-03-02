package api;

import model.*;
import service.*;

import java.util.*;

public class AdminResource {

    private final CustomerService cs = CustomerService.getInstance();
    private final ReservationService rs = ReservationService.getInstance();

    /* ---------------- ADD METHODS ---------------- */

    public void addRoom(IRoom room){
        boolean added = rs.addRoom(room);

        if(!added){
            throw new IllegalArgumentException(
                    "Room already exists");
        }
    }

    public void addCustomer(String first,
                            String last,
                            String email){

        cs.addCustomer(new Customer(first,last,email));
    }

    /* ---------------- VIEW METHODS ---------------- */

    public Collection<Customer> getAllCustomers(){
        return cs.getAllCustomers();
    }

    public Collection<IRoom> getAllRooms(){
        return rs.getAllRooms();
    }

    public Collection<Reservation> getAllReservations(){
        return rs.getAllReservations();
    }
}
