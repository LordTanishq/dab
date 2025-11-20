import java.rmi.Naming;

public class Client {
    public static void main(String[] args) {
        try {
            Task stub = (Task) Naming.lookup("rmi://localhost/RemoteExecEngine");
            System.out.println("Result: " + stub.executeTask(() -> "Hello"));
        } catch (Exception e) {
            System.out.println("Client exception: " + e);
        }
    }
}
