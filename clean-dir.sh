echo "Starting cleaning..."
cd tests; /bin/rm -v test-c-*.c primes-py-*.py first-1000-primes.txt;cd ..;
/bin/rm -rf build;
/bin/rm -rf tappy.egg-info
/bin/rm trippy.py tappy-current.py
echo "Cleaning done"