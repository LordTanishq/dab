import java.rmi.Remote;

public interface Task extends Remote {
    <T> T executeTask(TaskCode<T> code);
}