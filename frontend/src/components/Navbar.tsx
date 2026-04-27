import { LogOut, Menu, Search, ShoppingCart, User, X } from 'lucide-react';
import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { useCart } from '../context/CartContext';

export default function Navbar() {
  const { user, logout } = useAuth();
  const { cart } = useCart();
  const navigate = useNavigate();
  const [search, setSearch] = useState('');
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  const handleSearch = (e: React.FormEvent) => {
    e.preventDefault();
    if (search.trim()) {
      navigate(`/products?search=${encodeURIComponent(search.trim())}`);
      setSearch('');
    }
  };

  return (
    <nav className="bg-white shadow-sm sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">
          <Link to="/" className="flex items-center gap-2 text-xl font-bold text-indigo-600">
            <ShoppingCart className="w-6 h-6" />
            ShopHub
          </Link>

          <form onSubmit={handleSearch} className="hidden md:flex flex-1 max-w-md mx-8">
            <div className="relative w-full">
              <input
                type="text"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder="Search products..."
                className="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent"
              />
              <Search className="absolute left-3 top-2.5 w-4 h-4 text-gray-400" />
            </div>
          </form>

          <div className="hidden md:flex items-center gap-4">
            <Link to="/products" className="text-gray-600 hover:text-indigo-600 font-medium">
              Products
            </Link>

            {user ? (
              <>
                <Link to="/cart" className="relative text-gray-600 hover:text-indigo-600">
                  <ShoppingCart className="w-5 h-5" />
                  {cart && cart.total_items > 0 && (
                    <span className="absolute -top-2 -right-2 bg-indigo-600 text-white text-xs w-5 h-5 flex items-center justify-center rounded-full">
                      {cart.total_items}
                    </span>
                  )}
                </Link>
                <Link to="/orders" className="text-gray-600 hover:text-indigo-600 font-medium">
                  Orders
                </Link>
                {user.is_admin && (
                  <Link to="/admin" className="text-gray-600 hover:text-indigo-600 font-medium">
                    Admin
                  </Link>
                )}
                <div className="flex items-center gap-2 text-sm text-gray-600">
                  <User className="w-4 h-4" />
                  <span>{user.username}</span>
                </div>
                <button
                  onClick={logout}
                  className="text-gray-600 hover:text-red-600"
                  title="Logout"
                >
                  <LogOut className="w-5 h-5" />
                </button>
              </>
            ) : (
              <div className="flex gap-2">
                <Link
                  to="/login"
                  className="px-4 py-2 text-indigo-600 font-medium hover:bg-indigo-50 rounded-lg"
                >
                  Login
                </Link>
                <Link
                  to="/register"
                  className="px-4 py-2 bg-indigo-600 text-white font-medium rounded-lg hover:bg-indigo-700"
                >
                  Sign Up
                </Link>
              </div>
            )}
          </div>

          <button
            onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
            className="md:hidden text-gray-600"
          >
            {mobileMenuOpen ? <X className="w-6 h-6" /> : <Menu className="w-6 h-6" />}
          </button>
        </div>

        {mobileMenuOpen && (
          <div className="md:hidden pb-4 space-y-2">
            <form onSubmit={handleSearch} className="mb-2">
              <input
                type="text"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder="Search products..."
                className="w-full pl-4 pr-4 py-2 border border-gray-300 rounded-lg"
              />
            </form>
            <Link to="/products" className="block px-4 py-2 text-gray-600 hover:bg-gray-100 rounded" onClick={() => setMobileMenuOpen(false)}>
              Products
            </Link>
            {user ? (
              <>
                <Link to="/cart" className="block px-4 py-2 text-gray-600 hover:bg-gray-100 rounded" onClick={() => setMobileMenuOpen(false)}>
                  Cart ({cart?.total_items || 0})
                </Link>
                <Link to="/orders" className="block px-4 py-2 text-gray-600 hover:bg-gray-100 rounded" onClick={() => setMobileMenuOpen(false)}>
                  Orders
                </Link>
                {user.is_admin && (
                  <Link to="/admin" className="block px-4 py-2 text-gray-600 hover:bg-gray-100 rounded" onClick={() => setMobileMenuOpen(false)}>
                    Admin
                  </Link>
                )}
                <button onClick={() => { logout(); setMobileMenuOpen(false); }} className="block w-full text-left px-4 py-2 text-red-600 hover:bg-gray-100 rounded">
                  Logout
                </button>
              </>
            ) : (
              <>
                <Link to="/login" className="block px-4 py-2 text-indigo-600 hover:bg-gray-100 rounded" onClick={() => setMobileMenuOpen(false)}>
                  Login
                </Link>
                <Link to="/register" className="block px-4 py-2 bg-indigo-600 text-white rounded text-center" onClick={() => setMobileMenuOpen(false)}>
                  Sign Up
                </Link>
              </>
            )}
          </div>
        )}
      </div>
    </nav>
  );
}
