#include <iostream>
#include<string>
#include <stack>
using namespace std;

void reverseString(string str)
{
    stack<char> s;

    for (char ch : str)
        s.push(ch);

    cout << "Original String: " << str << endl;
    cout << "Reversed String: ";

    while (!s.empty())
    {
        cout << s.top();
        s.pop();
    }
    cout << endl;
}

void palindrome(string str)
{
    stack<char> s;

    for (char ch : str)
        s.push(ch);

    string rev = "";

    while (!s.empty())
    {
        rev += s.top();
        s.pop();
    }

    if (str == rev)
        cout << "String is Palindrome";
    else
        cout << "String is Not Palindrome";
}

int main()
{
    string str;

    cout << "Enter string: ";
    cin >> str;

    reverseString(str);
    palindrome(str);

    return 0;
}


/* This is checking palindrome without using stack
class Solution {
public:
    bool isPalindrome(string s) {
        int left = 0;
        int right = s.size() - 1;

        while (left < right) {
            // skip non-alphanumeric characters from both ends
            while (left < right && !isalnum((unsigned char)s[left])) {
                left++;
            }
            while (left < right && !isalnum((unsigned char)s[right])) {
                right--;
            }

            if (tolower((unsigned char)s[left]) != tolower((unsigned char)s[right])) {
                return false;
            }

            left++;
            right--;
        }
        return true;
    }
};*/
