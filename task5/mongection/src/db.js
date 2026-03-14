const User = require('./models/user');

const register = async (user) => {

    try { 
        const { name, email, password } = user;

        const existUser = await User.findOne({email: email});

        if(existUser) { return null }

        const newUser = new User({
            name: name,
            email: email,
            password: password
        });

        await newUser.save();

        return newUser;
    }

    catch(error) { throw error; }
    
}

const login = async (credentials) => {

    try {
        const { email, password } = credentials;

        if (typeof email !== 'string' || typeof password !== 'string') {
            throw new Error('Invalid input: email and password must be strings');
        }

        const existsUser = await User.find({$and: [ { email: email}, { password: password} ]});

        if(!existsUser) { return null;}

        const returnUser = existsUser.map((user) => {
            return user.email
        })


        return returnUser;
    }

    catch(error) { throw error; }
    

}

module.exports = {
    register,
    login
};