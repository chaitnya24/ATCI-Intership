package model;

import java.util.regex.Pattern;

public class Customer {

    private final String firstName;
    private final String lastName;
    private final String email;

    public Customer(String f,String l,String e){
        if(!Pattern.matches("^[A-Za-z0-9+_.-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}$",e)) throw new IllegalArgumentException("Invalid Email");
        firstName=f; lastName=l; email=e;
    }

    public String getEmail(){return email;}

    public String toString(){return firstName+" "+lastName+" ("+email+")";}
}