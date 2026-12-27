# Five Security Risks and Solutions

1. **Unauthorized access:** someone may use an endpoint without permission.  
   **Solution:** authenticate users and check their role on every protected request.

2. **Weak passwords:** easy-to-guess passwords may let others access an account.  
   **Solution:** require strong passwords, rate-limit login attempts, and store passwords with a suitable password-hashing algorithm.

3. **Data exposure:** private user or task information may be revealed.  
   **Solution:** return only necessary fields and restrict sensitive endpoints.

4. **Unencrypted communication:** data may be read while travelling across a network.  
   **Solution:** use HTTPS with TLS in production.

5. **Unsafe input:** unexpected input may cause errors or unwanted changes.  
   **Solution:** validate input, set size limits, and use safe data-handling methods.
