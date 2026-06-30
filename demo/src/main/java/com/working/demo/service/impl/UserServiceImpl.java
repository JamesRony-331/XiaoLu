package com.working.demo.service.impl;

import com.working.demo.entity.dto.TokenUserDTO;
import com.working.demo.entity.dto.user.UserLoginDTO;
import com.working.demo.entity.dto.user.UserRegisterDTO;
import com.working.demo.entity.enums.ResponseCodeEnum;
import com.working.demo.entity.po.UserPO;
import com.working.demo.entity.vo.PublicVO.LoginVO;
import com.working.demo.entity.vo.user.UserVO;
import com.working.demo.exception.BusinessException;
import com.working.demo.mapper.UserMapper;
import com.working.demo.service.UserService;
import com.working.demo.utils.StringTools;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;
import java.util.Objects;

@Service
public class UserServiceImpl implements UserService {

    @Resource
    private UserMapper userMapper;

    @Override
    public LoginVO login(UserLoginDTO loginDTO) {
        UserPO user = userMapper.selectByPhone(loginDTO.getPhone());
        if (user == null || !Objects.equals(user.getStatus(), 1)) {
            throw new BusinessException("账号不存在或已停用");
        }

        String password = encryptPassword(loginDTO.getPassword(), user.getSalt());
        if (!Objects.equals(password, user.getPassword())) {
            throw new BusinessException("手机号或密码错误");
        }

        LoginVO loginVO = new LoginVO();
        loginVO.setToken(TokenUserDTO.generateToken(String.valueOf(user.getId()), false));
        loginVO.setUser(toUserVO(user));
        return loginVO;
    }

    @Override
    public UserVO register(UserRegisterDTO registerDTO) {
        if (!StringTools.isEmpty(registerDTO.getConfirmPassword())
                && !Objects.equals(registerDTO.getPassword(), registerDTO.getConfirmPassword())) {
            throw new BusinessException("两次密码不一致");
        }

        UserPO existUser = userMapper.selectByPhone(registerDTO.getPhone());
        if (existUser != null) {
            throw new BusinessException(ResponseCodeEnum.CODE_601.getCode(), "手机号已注册");
        }

        String salt = StringTools.getRandomString(8);
        UserPO user = new UserPO();
        user.setName(registerDTO.getName());
        user.setPhone(registerDTO.getPhone());
        user.setCommunity(registerDTO.getCommunity());
        user.setRoom(registerDTO.getRoom());
        user.setSalt(salt);
        user.setPassword(encryptPassword(registerDTO.getPassword(), salt));
        user.setStatus(1);

        userMapper.insert(user);
        return toUserVO(user);
    }

    private String encryptPassword(String password, String salt) {
        return StringTools.encodeByMD5(password + salt);
    }

    private UserVO toUserVO(UserPO user) {
        UserVO userVO = new UserVO();
        userVO.setId(user.getId());
        userVO.setName(user.getName());
        userVO.setPhone(user.getPhone());
        userVO.setCommunity(user.getCommunity());
        userVO.setRoom(user.getRoom());
        return userVO;
    }
}
