package model;

import java.util.Date;

public class Reservation {

    private final Customer customer;
    private final IRoom room;
    private final Date checkIn;
    private final Date checkOut;

    public Reservation(Customer customer, IRoom room,
                       Date checkIn, Date checkOut) {
        this.customer = customer;
        this.room = room;
        this.checkIn = checkIn;
        this.checkOut = checkOut;
    }

    public Customer getCustomer() {
        return customer;
    }

    public IRoom getRoom() {
        return room;
    }

    public Date getCheckInDate() {
        return checkIn;
    }

    public Date getCheckOutDate() {
        return checkOut;
    }

    // 🔥 FIX: now prints dates
    @Override
    public String toString() {
        return customer +
                " booked " + room +
                " | Check-in: " + checkIn +
                " | Check-out: " + checkOut;
    }
}
