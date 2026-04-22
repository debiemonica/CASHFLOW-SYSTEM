package cashflowproject;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.math.BigDecimal;
import java.util.*;

@RestController
@RequestMapping("/api")
@CrossOrigin(origins = "*")
public class UserController {

    @Autowired
    private UserRepository userRepository;

    @Autowired
    private ExpenseRepository expenseRepository;

    @GetMapping("/users")
    public ResponseEntity<?> getAllUsers() {
        return ResponseEntity.ok(userRepository.findAll());
    }

    @GetMapping("/users/{id}")
    public ResponseEntity<?> getUserById(@PathVariable Long id) {
        Optional<User> user = userRepository.findById(id);
        if (user.isEmpty()) return ResponseEntity.notFound().build();
        return ResponseEntity.ok(user.get());
    }

    @PutMapping("/users/{id}/money")
    public ResponseEntity<?> updateMoney(@PathVariable Long id, @RequestBody Map<String, Object> body) {
        Optional<User> optUser = userRepository.findById(id);
        if (optUser.isEmpty()) return ResponseEntity.notFound().build();
        User user = optUser.get();
        BigDecimal amount = new BigDecimal(body.get("total_money").toString());
        user.setTotalMoney(amount);
        userRepository.save(user);
        return ResponseEntity.ok(user);
    }

    @GetMapping("/users/{id}/expenses")
    public ResponseEntity<?> getUserExpenses(@PathVariable Long id) {
        List<Expense> expenses = expenseRepository.findByUserIdOrderByDateDescCreatedAtDesc(id);
        return ResponseEntity.ok(expenses);
    }

    @GetMapping("/users/{id}/summary")
    public ResponseEntity<?> getUserSummary(@PathVariable Long id) {
        Optional<User> optUser = userRepository.findById(id);
        if (optUser.isEmpty()) return ResponseEntity.notFound().build();
        User user = optUser.get();

        List<Expense> expenses = expenseRepository.findByUserId(id);
        BigDecimal totalSpent = expenses.stream()
            .map(Expense::getAmount)
            .reduce(BigDecimal.ZERO, BigDecimal::add);

        List<Object[]> byCategory = expenseRepository.findCategoryTotalsByUserId(id);
        List<Map<String, Object>> categoryList = new ArrayList<>();
        for (Object[] row : byCategory) {
            Map<String, Object> map = new HashMap<>();
            map.put("category", row[0]);
            map.put("total", row[1]);
            categoryList.add(map);
        }

        Map<String, Object> summary = new HashMap<>();
        summary.put("user", user);
        summary.put("total_spent", totalSpent);
        summary.put("remaining", user.getTotalMoney());
        summary.put("by_category", categoryList);
        summary.put("total_transactions", expenses.size());

        return ResponseEntity.ok(summary);
    }

    @DeleteMapping("/users/{id}")
    public ResponseEntity<?> deleteUser(@PathVariable Long id) {
        if (!userRepository.existsById(id)) return ResponseEntity.notFound().build();
        userRepository.deleteById(id);
        return ResponseEntity.ok(Map.of("message", "User deleted successfully"));
    }

    @GetMapping("/status")
    public ResponseEntity<?> status() {
        return ResponseEntity.ok(Map.of(
            "status", "running",
            "service", "CashFlow Spring Boot API",
            "port", 8081
        ));
    }
}