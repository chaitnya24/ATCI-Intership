package service;

import model.Customer;
import java.util.*;

public class CustomerService {

    private static CustomerService instance;

    // Collection to store customers
    private final List<Customer> customers = new ArrayList<>();

    private CustomerService(){}

    public static CustomerService getInstance(){
        if(instance == null){
            instance = new CustomerService();
        }
        return instance;
    }

    /* ---------- PUBLIC METHODS ---------- */

    public void addCustomer(Customer customer){
        customers.add(customer);
    }

    public Customer getCustomer(String email){
        return findByEmail(email);
    }

    // REQUIRED
    public Collection<Customer> getAllCustomers(){
        return customers;
    }

    /* ---------- PRIVATE METHOD ---------- */

    // Reviewer requirement
    private Customer findByEmail(String email){

        for(Customer c : customers){
            if(c.getEmail().equalsIgnoreCase(email)){
                return c;
            }
        }
        return null;
    }
}
