import java.rmi.Naming;

public class Server {
    public static void main(String[] args) {
        try {
            Naming.rebind("RemoteExecEngine", new TaskImpl());
            System.out.println("Server ready...");
        } catch (Exception e) {
            System.out.println("Server exception: " + e);
        }
    }
}

