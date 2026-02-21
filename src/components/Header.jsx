import { Link } from 'react-router-dom';
import { useCart } from './CartContext';
import './Header.css';

function Header() {
  const { cart } = useCart();

  return (
    <header className="header">
      <div className="logo">
        <Link to="/" style={{ textDecoration: 'none', color: 'white' }}>
          <h1>Shoe Shop</h1>
        </Link>
      </div>
      <nav>
        <ul>
          <li><Link to="/">Home</Link></li>
          <li><Link to="/products">Products</Link></li>
          <li><Link to="/cart">Cart ({cart.length})</Link></li>
          <li><Link to="/about">About</Link></li>
        </ul>
      </nav>
    </header>
  );
}

export default Header;