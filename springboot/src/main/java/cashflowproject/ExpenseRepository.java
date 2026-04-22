package cashflowproject;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import java.util.List;
import java.util.Map;

public interface ExpenseRepository extends JpaRepository<Expense, Long> {
    List<Expense> findByUserId(Long userId);
    List<Expense> findByUserIdOrderByDateDescCreatedAtDesc(Long userId);

    @Query("SELECT e.category as category, SUM(e.amount) as total FROM Expense e WHERE e.userId = :userId GROUP BY e.category")
    List<Object[]> findCategoryTotalsByUserId(Long userId);
}