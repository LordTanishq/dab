import java.rmi.Naming;

public class Client {
    public static void main(String[] args) {
        try {
            KeyService stub = (KeyService) Naming.lookup("rmi://localhost/KeyService");
            System.out.println("Created Key: " + stub.createKey());
        } catch (Exception e) {
            System.out.println("Client Error: " + e.getMessage());
        }
    }
}
