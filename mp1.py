import math

class DualNumber:
    """A class for dual numbers"""

    def __init__(self, re, inf):
        """The constructor of the class of dual numbers.

        Args:
            re (float): real part
            inf (float): infinitesimal part
        """
        self.re = re
        self.inf = inf

    def __str__(self):
        """Conversion of the class into a string

        Returns:
            str: A string of the form "{re}+/-{inf}eps"
        """
        if self.inf < 0:
            return f'{self.re}-{-self.inf}eps'
        else:
            return f'{self.re}+{self.inf}eps'

    def __eq__(self, other):
        """Check if two dual numbers are equal

        Args:
            other (DualNumber): Dual number to compare

        Returns:
            bool: True if the dual numbers are equal, False otherwise
        """
        return self.re == other.re and self.inf == other.inf

    # Exercise 1: real and infinitesimal
    def real(self):
        """Retrieve real part
        
        Returns:
            float: Real part
        """
        return self.re

    def infinitesimal(self):
        """Retrieve infinitesimal part
        
        Returns:
            float: Infinitesimal part
        """
        return self.inf

    # Exercise 2: neg
    def __neg__(self):
        """Negation of the dual number
        
        Returns:
            DualNumber: Negated dual number
        """
        return DualNumber(-self.re, -self.inf)

    # Exercise 3: add and sub between two dual numbers
    def add_dn(self, other):
        """Addition of dual numbers
        
        Args:
            other (DualNumber): Dual number to add
        
        Returns:
            DualNumber: Sum of dual numbers
        """
        return DualNumber(self.re + other.re, self.inf + other.inf)

    def sub_dn(self, other):
        """Subtraction of dual numbers
        
        Args:
            other (DualNumber): Dual number to subtract
        
        Returns:
            DualNumber: Difference of dual numbers
        """
        return DualNumber(self.re - other.re, self.inf - other.inf)

    # Exercise 4: add and sub between dual number and other types
    #   Calling add_dn or sub_dn with other types not having .re and .inf attributes we get an error.
    #   Hence, we need to distinguish type cases in __add__ and __sub__.
    def __add__(self, other):
        """Addition of dual numbers
        
        Args:
            other (DualNumber | float | int): Number to add
        
        Returns:
            DualNumber: Sum of dual numbers
        """
        if not isinstance(other, (float, int, DualNumber)):
            raise TypeError(f'Unsupported operand type(s) for +: DualNumber and {type(other)}')

        if isinstance(other, (float, int)):
            other = DualNumber(other, 0)
        return self.add_dn(other)

    def __sub__(self, other):
        """Subtraction of dual numbers
        
        Args:
            other (DualNumber | float | int): Number to subtract
        
        Returns:
            DualNumber: Difference of dual numbers
        """
        if not isinstance(other, (float, int, DualNumber)):
            raise TypeError(f'Unsupported operand type(s) for -: DualNumber and {type(other)}')

        if isinstance(other, (float, int)):
            other = DualNumber(other, 0)
        return self.sub_dn(other)

    def __radd__(self, other):
        return self.__add__(other)

    def __rsub__(self, other):
        return self.__sub__(other)

    # Exercise 5: mul between dual numbers
    #   __mul__ is only applied if first operand is of type DualNumber.
    #   To define the multiplication if the first operand is of type int or float,
    #   we have to define the __rmul__ function
    def __mul__(self, other):
        """Multiplication of dual numbers
        
        Args:
            other (DualNumber | float | int): Number to multiply
        
        Returns:
            DualNumber: Product of dual numbers
        """
        if not isinstance(other, (float, int, DualNumber)):
            raise TypeError(f'Unsupported operand type(s) for *: DualNumber and {type(other)}')

        if isinstance(other, (float, int)):
            other = DualNumber(other, 0)
        return DualNumber(self.re * other.re, self.re * other.inf + self.inf * other.re)

    def __rmul__(self, other):
        return self.__mul__(other)

    # Exercise 6: div between dual number
    #   Numbers that have a multiplicative inverse: all numbers with real part != 0 
    #   Multiplicative inverse for (a, b)^(-1) = (a^(-1), -ba^(-2))
    def __truediv__(self, other):
        """Division of dual numbers
        
        Args:
            other (DualNumber | float | int): Number to divide
        
        Returns:
            DualNumber: Quotient of dual numbers
        """
        if not isinstance(other, (float, int, DualNumber)):
            raise TypeError(f'Unsupported operand type(s) for /: DualNumber and {type(other)}')

        if isinstance(other, (float, int)):
            other = DualNumber(other, 0)

        if other.re == 0:
            raise ZeroDivisionError('Cannot divide by zero')  # more accurate than ArithmeticError

        other_inverse = DualNumber(other.re**(-1), -other.inf * other.re**(-2))
        return self.__mul__(other_inverse)

    def __rtruediv__(self, other):
        if not isinstance(other, (float, int, DualNumber)):
            raise TypeError(f'Unsupported operand type(s) for /: DualNumber and {type(other)}')

        if isinstance(other, (float, int)):
            other = DualNumber(other, 0)
        return other.__truediv__(self)

    # Exercise 7: exp between dual numbers
    #   given: f(x + yeps) = f(x) + yf'(x)eps
    #   => exp(x + yeps) = exp(x) + yexp(x)eps
    def exp(self):
        """Exponential of dual number
        
        Returns:
            DualNumber: Exponential of dual number
        """
        return DualNumber(math.exp(self.re), math.exp(self.re) * self.inf)

    # Exercise 8: sin and cos for dual numbers
    #   given: f(x + yeps) = f(x) + yf'(x)eps
    #   => sin(x + yeps) = sin(x) + ycos(x)eps
    #   => cos(x + yeps) = cos(x) - ysin(x)eps
    def sin(self):
        """Sine of dual number
        
        Returns:
            DualNumber: Sine of dual number
        """
        return DualNumber(math.sin(self.re), math.cos(self.re) * self.inf)

    def cos(self):
        """Cosine of dual number
        
        Returns:
            DualNumber: Cosine of dual number
        """
        return DualNumber(math.cos(self.re), -math.sin(self.re) * self.inf)

# Exercise 9: calculate derivative of sin(x) with help of DualNumber
def sin_(x: float) -> float:
    """Calculate derivative of sin(x) with help of DualNumber
    
    Args:
        x (float): Number to calculate sin'(x)
    
    Returns:
        float: sin'(x)
    """
    z = DualNumber(x, 1.)
    return z.sin().infinitesimal()

# Exercise 10: calculate derivative of exp(sin(-4x+8)) with help of DualNumber
def exp_sin_neg4x_plus_8_(x: float) -> float:
    """Calculate derivative of exp(sin(-4x+8)) with help of DualNumber
    
    Args:
        x (float): Number to calculate exp(sin(-4x+8))'(x)
    
    Returns:
        float: exp(sin(-4x+8))'(x)
    """
    z = DualNumber(x, 1.)
    return (-4 * z + 8).sin().exp().infinitesimal()

# Exercise 11: proof for P_n(x+ye) = P_n(x) + yP'_n(x)e for a polynome P_n(x) of degree n
#   given: (a+be)+(c+de) = (a+c) + (b+d)e and (a+be)(c+de) = ac + (ad+bc)e + bde^2
#   => P_n(x+ye) = P_n(x) + yP'_n(x)e
#   but why?
#   

# Tests
def ex1_tests():
    z = DualNumber(1., 2.)
    assert z.real() == 1.
    assert z.infinitesimal() == 2.

def ex2_tests():
    z = DualNumber(1., 2.)
    assert -z == DualNumber(-1., -2.)
    assert -(-z) == z

def ex3_tests():
    z = DualNumber(1., 2.)
    assert z.add_dn(DualNumber(3., 4.)) == DualNumber(4., 6.)
    assert z.sub_dn(DualNumber(3., 4.)) == DualNumber(-2., -2.)

def ex4_tests():
    z = DualNumber(1., 2.)
    assert 1 + z == DualNumber(2., 2.)
    assert z + DualNumber(1., 2.) == DualNumber(2., 4.)
    assert z - 1 == DualNumber(0., 2.)
    assert z - DualNumber(1., 2.) == DualNumber(0., 0.)

def ex5_tests():
    z = DualNumber(1., 2.)
    assert z * DualNumber(1., 2.) == DualNumber(1., 4.)
    assert z * 1 == DualNumber(1., 2.)
    assert 1 * z == DualNumber(1., 2.)
    assert z * 0 == DualNumber(0., 0.)
    assert 0 * z == DualNumber(0., 0.)
    z = DualNumber(3., 2.)
    assert z * DualNumber(4., 2.) == DualNumber(12., 14.)
    assert DualNumber(3., -5.) * z == DualNumber(9., -9.)

def ex6_tests():
    z = DualNumber(1., 2.)
    assert z / DualNumber(1., 2.) == DualNumber(1., 0.)
    assert z / 1 == DualNumber(1., 2.)
    assert 1 / z == DualNumber(1., -2.)
    assert 0 / z == DualNumber(0., 0.)
    z = DualNumber(3., 2.)
    assert z / DualNumber(4., 2.) == DualNumber(3./4., 1./8.)
    assert math.fabs(((DualNumber(3., -5.) / z) - DualNumber(1., -7./3.)).infinitesimal()) < 1e-5
    assert math.fabs(((DualNumber(3., -5.) / z) - DualNumber(1., -7./3.)).real()) < 1e-5
    assert DualNumber(17., 0.) / z == 17. / z

def ex7_tests():
    z = DualNumber(0., 1.)
    assert z.exp() == DualNumber(1., 1.)
    z = DualNumber(1., 2.)
    assert z.exp() == DualNumber(math.exp(1.), math.exp(1.) * 2.)
    z = DualNumber(3., 2.)
    assert z.exp() == DualNumber(math.exp(3.), math.exp(3.) * 2.)

def ex8_tests():
    z = DualNumber(0., 1.)
    assert z.sin() == DualNumber(0., 1.)
    z = DualNumber(1., 2.)
    assert z.sin() == DualNumber(math.sin(1.), math.cos(1.) * 2.)
    z = DualNumber(3., 2.)
    assert z.sin() == DualNumber(math.sin(3.), math.cos(3.) * 2.)
    z = DualNumber(3., 2.)
    assert z.cos() == DualNumber(math.cos(3.), -math.sin(3.) * 2.)

def ex9_tests():
    assert sin_(0.) == 1.
    assert sin_(1.) == math.cos(1.)
    assert sin_(3.) == math.cos(3.)

def ex10_tests():
    expected = -4 * math.exp(math.sin(4)) * (math.cos(2) - math.sin(2)) * (math.sin(2) + math.cos(2))
    assert math.fabs(exp_sin_neg4x_plus_8_(1.) - expected) < 1e-5

tests = [ex1_tests, ex2_tests, ex3_tests, ex4_tests, ex5_tests, ex6_tests, ex7_tests, ex8_tests, ex9_tests, ex10_tests]

if __name__ == '__main__':
    for test in tests:
        print(f'Running {test.__name__}:', flush=True, end=' ')
        test()
        print('PASSED')
