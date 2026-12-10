B10 Answer

i) Matrix operations

x @ x =
tensor([[ 7., 10.],
        [15., 22.]])

x.mean(dim=0) =
tensor([2., 3.])

ii) Gradient

Given \(y = 2t^2 + 5t\), its derivative is:

\[
\frac{dy}{dt} = 4t + 5
\]

At \(t = 3\):

\[
\frac{dy}{dt} = 4(3) + 5 = 17
\]

Therefore, after y.backward(), t.grad is tensor(17.).

iii) nn.Linear(4, 3)

- Weight shape: (3, 4)
- Learnable parameters: 15 (12 weights + 3 biases)
