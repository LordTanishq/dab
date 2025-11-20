import java.rmi.Naming;

public class Server {
    public static void main(String[] args) {
        try {
            Naming.rebind("KeyService", new KeyServiceImpl());
            System.out.println("Server running...");
        } catch (Exception e) {
            System.out.println("Server error: " + e);
        }
    }
}
